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


def test_cli_exit_codes():
    d = pathlib.Path(tempfile.mkdtemp())
    good, bad = d / "good.sql", d / "bad.sql"
    good.write_text("select 1;\n")
    bad.write_text("select 1; drop table x;\n")
    assert g.main([str(good)]) == 0
    assert g.main([str(good), str(bad)]) == 1
    assert g.main([]) == 2
