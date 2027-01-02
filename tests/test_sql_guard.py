import importlib.util
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("sql_guard", ROOT / "skills/data-analyst-agent/scripts/sql_guard.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


def test_plain_select_passes():
    assert g.check("set transaction read only;\nselect count(*) from accounts where updated_at > now();\n") == []


def test_each_write_word_fails():
    for word in ("insert into t values (1)", "update t set a = 1", "delete from t", "drop table t",
                 "alter table t add c int", "create table t (a int)", "grant select on t to x", "truncate t"):
        assert g.check(word), word


def test_words_in_comments_and_strings_are_ignored():
    sql = "-- do not delete rows\n/* update later\n drop nothing */\nselect 'insert' as label, \"create\" from t;\n"
    assert g.check(sql) == []


def test_line_number_is_reported():
    problems = g.check("select 1;\n\ndelete from accounts;\n")
    assert problems == ["line 3: 'delete' is not allowed in a read-only query"]


def test_select_for_update_fails():
    assert g.check("select * from jobs for update;")


def test_doubled_quote_inside_string():
    assert g.check("select 'it''s fine; drop' as x;") == []


def test_select_into_creates_a_table_and_fails():
    assert g.check("select * into new_table from accounts;") == ["line 1: 'into' is not allowed in a read-only query"]
    assert g.check("select a into outfile '/tmp/x' from t;")
    assert g.check("replace into t values (1);")


def test_statement_must_start_like_a_query():
    for bad in ("exec sp_x;", "set role admin;", "lock table t;", "refresh materialized view v;", "attach database 'x' as y;",
                "set transaction read write;", "select 1;\nset session_replication_role = replica;", "begin; exec sp_x;"):
        assert g.check(bad), bad
    assert g.check("select 1;\nexec sp_x;") == ["line 2: a statement that starts with 'exec' is not a read-only query"]


def test_safe_wrappers_pass():
    sql = "begin;\nset transaction read only;\nset local statement_timeout = '30s';\n(select 1) union (select 2);\ncommit;\n"
    assert g.check(sql) == []
    assert g.check("with a as (select 1) select * from a;\nexplain select 1;\nvalues (1)") == []


def test_text_that_hides_a_write_fails():
    for bad in ("select 1 /*! ; delete from t */;", "select 'open ; delete from t;", "select 1 /* open ; delete from t;",
                "select 'a\\''; delete from t; --'", "select $$open ; delete from t;"):
        assert g.check(bad), bad


def test_cli_exit_codes():
    d = pathlib.Path(tempfile.mkdtemp())
    good, bad = d / "good.sql", d / "bad.sql"
    good.write_text("select 1;\n")
    bad.write_text("select 1; drop table x;\n")
    assert g.main([str(good)]) == 0
    assert g.main([str(good), str(bad)]) == 1
    assert g.main([]) == 2


# --- hard inputs that used to pass as read-only ------------------------------------------------------------
def cli(*files):
    import contextlib, io
    d, out, names = pathlib.Path(tempfile.mkdtemp()), io.StringIO(), []
    for i, data in enumerate(files):
        names.append(str(d / f"{i}.sql"))
        if data is not None:
            pathlib.Path(names[-1]).write_bytes(data)
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = g.main(names)
    return code, out.getvalue()


def test_a_backslash_command_fails():
    for bad in ("select 'drop table '||tablename from pg_tables \\gexec", "\\! rm x", "select 1;\n\\i other.sql"):
        assert any("backslash command" in p for p in g.check(bad)), bad
    assert g.check("select '\\d' as x;") == []


def test_dashes_with_no_space_are_code_in_mysql():
    for bad in ("select 1--1; drop table users", "select 1--1 into outfile 'x'", "select 1--' \n ' ; delete from t; -- '"):
        assert g.check(bad), bad
    for good in ("select 1 -- drop it; it's old", "select 1 --note\n", "-----\nselect 1", "--\nselect 1"):
        assert g.check(good) == [], good


def test_comment_and_name_styles_that_can_hide_a_write():
    for bad in ("select 1 # it's\n; delete from t; -- '", "/* /* */ ' */ ; delete from t; -- '\nselect 1", "select [a'] from t; delete from t; -- '"):
        assert g.check(bad), bad
    for good in ("select data #> '{a}', data #>> '{a,b}' from t", "select array['a', 'b'], arr[1] from t", "select 1 # note"):
        assert g.check(good) == [], good


def test_files_that_cannot_be_read_do_not_hide_the_others():
    code, out = cli("select 'caf\u00e9'".encode("latin-1"), b"delete from t;", None)
    assert code == 2 and out.count("error:") == 2 and "'delete' is not allowed" in out, out


def test_a_byte_order_mark_is_ignored_and_an_empty_file_is_not_read_only():
    for enc in ("utf-8-sig", "utf-16"):
        assert cli("select 1;".encode(enc))[0] == 0
    for empty in (b"", b"-- only a note\n", b" ;\n"):
        code, out = cli(empty)
        assert code == 2 and "read-only" not in out, out


# --- writes that passed as read-only, found on 2 Jan 2027 ---------------------------------------------------
def test_a_lone_carriage_return_ends_a_comment_in_postgres():
    assert g.check("select 1; -- note\rdelete from t;\r")
    assert g.check("select 1; -- note\r\nselect 2;\r\n") == []


def test_dollar_quotes_with_a_digit_and_names_with_dollars():
    assert any("'delete'" in p for p in g.check("select $a1$ it's $a1$; delete from t; -- '"))
    assert any("'delete'" in p for p in g.check("select a$$ from t; delete from t; select b$$ from t"))
    for good in ("select $a1$ don't drop $a1$", "select $$don't drop$$", "select $tag$ update $tag$ as x, $1"):
        assert g.check(good) == [], good


def test_a_hash_note_that_closes_and_opens_a_comment():
    assert g.check("select 1 # */ /*\n; delete from t; -- */")
    assert g.check("select 1 # a /* note */\n") == []


def test_exec_on_its_own_line_without_a_semicolon():
    assert g.check("select 1\nexec sp_cleanup\n") == ["line 2: 'exec' is not allowed in a read-only query"]
    assert g.check("select 1\n  EXECUTE ('x')\n")
    for good in ("select\n  exec as x,\n  execute\nfrom t", "select 1 from t where\n exec is null", "select a\nfrom t order by\nexec desc"):
        assert g.check(good) == [], good
