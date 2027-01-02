import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("why_it_moved", ROOT / "skills/data-analyst-agent/scripts/why_it_moved.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)


def run(data, *args, exclude=None):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        p = pathlib.Path(tmp) / "x.csv"
        p.write_bytes(data if isinstance(data, bytes) else data.encode())
        extra = []
        if exclude is not None:
            q = pathlib.Path(tmp) / "own.txt"
            q.write_text(exclude)
            extra = ["--exclude", str(q)]
        try:
            code = w.main([str(p), "--date", "day", *args, *extra])
        except SystemExit as e:
            code = e.code
    return code, out.getvalue()


def rows(spec, head="id,day,ok,src"):
    """spec: (day, how many, how many ok, src)"""
    out, n = [head], 0
    for d, many, ok, src in spec:
        for k in range(many):
            n += 1
            out.append(f"{n},{d},{'yes' if k < ok else 'no'},{src}")
    return "\n".join(out) + "\n"


TWO = [("2026-12-01", 200, 100, "a"), ("2026-12-07", 1, 0, "a"), ("2026-12-08", 200, 50, "a"), ("2026-12-14", 1, 0, "a")]


def test_empty_header_one_row_and_missing_column():
    for data in ("", "id,day\n", "id,day\n1,2026-12-01\n", "id,when\n1,2026-12-01\n", "id,day\n1,soon\n"):
        code, out = run(data)
        assert code == 2 and "why_it_moved:" in out, (data, out)
    assert "there is no column 'nope'" in run(rows(TWO), "--done", "nope")[1]
    assert "twice" in run("day,day\n2026-12-01,2026-12-02\n")[1]


def test_a_real_fall_and_a_small_one():
    code, out = run(rows(TWO), "--done", "ok")
    assert code == 0 and "100 of 201 (50%) -> 50 of 201 (25%). MOVED" in out, out
    small = [("2026-12-01", 20, 10, "a"), ("2026-12-07", 1, 0, "a"), ("2026-12-08", 20, 8, "a"), ("2026-12-14", 1, 0, "a")]
    out = run(rows(small), "--done", "ok")[1]
    assert "CANNOT TELL" in out and "MOVED" not in out and "READ: it sits" not in out, out


def test_parts_add_up_to_the_move():
    old = [{"s": "x", "_done": int(k < 30)} for k in range(60)] + [{"s": "y", "_done": int(k < 5)} for k in range(40)]
    new = [{"s": "x", "_done": int(k < 10)} for k in range(20)] + [{"s": "y", "_done": int(k < 9)} for k in range(70)] + [{"s": "z", "_done": 1}]
    parts = w.split(new, old, "s")
    move = 100 * (20 / 91 - 35 / 100)
    assert abs(sum(p[5] + p[6] for p in parts) - move) < 1e-9
    assert abs(sum(p[5] for p in parts)) > abs(sum(p[6] for p in parts)), "mostly mix"


def test_other_people_not_worse_ones():
    data = [("2026-12-01", 150, 90, "good"), ("2026-12-01", 50, 5, "bad"), ("2026-12-07", 1, 0, "bad"),
            ("2026-12-08", 50, 30, "good"), ("2026-12-08", 150, 15, "bad"), ("2026-12-14", 1, 0, "bad")]
    out = run(rows(data), "--done", "ok", "--by", "src")[1]
    assert "mostly other people, not worse ones" in out, out


def test_young_rows_are_left_out_not_counted_as_no():
    data = "id,day,paid on\n" + "".join(f"{k},2026-12-{1 + k % 21:02d},{'2026-12-%02d' % (1 + k % 21 + 2) if k % 21 < 19 else ''}\n" for k in range(210))
    out = run(data, "--done", "paid on", "--within", "3")[1]
    assert "younger than 3 days left out" in out and "70 of 70 (100%) -> 70 of 70 (100%)" in out, out
    assert "--within needs dates" in run(rows(TWO), "--done", "ok", "--within", "3")[1]


def test_a_day_with_no_rows_is_named():
    data = [(f"2026-11-{d:02d}", 6, 3, "a") for d in range(2, 30) if d != 25]
    code, out = run(rows(data))
    assert code == 1 and "Wed 2026-11-25: 0 rows, usually about 6" in out, out


def test_own_tests_leave_and_an_empty_list_stops():
    code, out = run(rows(TWO), "--id", "id", exclude="1\n2\n")
    assert "2 rows of your own tests left out" in out, out
    assert run(rows(TWO), "--id", "id", exclude="\n")[0] == 2
    assert "is in the file" in run(rows(TWO), "--id", "id", exclude="zzz\n")[1]
    assert run(rows(TWO), exclude="1\n")[0] == 2


def test_double_ids_odd_words_and_bad_dates_are_named():
    data = rows(TWO) + "1,2026-12-14,yes,a\n900,2026-12-14,perhaps,a\n901,31/31/2026,yes,a\n"
    code, out = run(data, "--id", "id", "--done", "ok", "--dates", "dmy")
    assert code == 1 and "1 rows have an id that was there before" in out and "'perhaps'" in out and "1 rows have no date" in out, out


def test_dates_two_ways_stop():
    data = "id,day\n1,03/04/2026\n2,04/05/2026\n"
    assert run(data)[0] == 2 and "--dates dmy" in run(data)[1]


def test_quotes_commas_semicolons_and_excel_marks():
    data = rows(TWO).replace(",a\n", ',"a, b ""c"""\n')
    assert "MOVED" in run(data, "--done", "ok")[1]
    assert "MOVED" in run(rows(TWO).replace(",", ";").encode("utf-16"), "--done", "ok")[1]


def test_ranges_against_known_values():
    lo, hi = w.wilson(56, 70)
    assert round(lo, 3) == 0.692 and round(hi, 3) == 0.877
    lo, hi = w.gap(56, 70, 48, 80)  # Newcombe 1998, method 10: 0.0524 to 0.3339
    assert round(lo, 4) == 0.0524 and round(hi, 4) == 0.3339
    assert abs(w.coin(8, 2) - 112 / 1024) < 1e-12


def test_example_week_and_four_weeks():
    base = [str(ROOT / "examples/signups.csv"), "--date", "signed_up", "--done", "activated_on", "--within", "7", "--id", "id", "--asof", "2026-12-27"]
    for extra, want in ((["--days", "7"], "nothing to act on yet"), (["--days", "28"], "device = phone")):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = w.main(base + extra)
        assert code == 1 and want in out.getvalue(), out.getvalue()


# --- rows lost without a word, found on 2 Jan 2027 ----------------------------------------------------------
def fortnight(skip=(), weeks=2, many=8):
    return [(f"2026-12-{d:02d}", many, many // 2, "a") for d in range(1, 7 * weeks + 1) if d not in skip]


def test_a_quote_that_never_closes_is_not_read_in_part():
    lines = rows(fortnight(weeks=3)).splitlines()
    lines[150] = lines[150][:-1] + '"6 inch'
    code, out = run("\n".join(lines) + "\n", "--done", "ok", "--asof", "2026-12-14")
    assert code == 2 and "line 151" in out and "never closed" in out, out
    code, out = run('id,day,ok\n1,2026-12-01,"' + "x\n" * 90000)
    assert code == 2 and "why_it_moved:" in out, out
    assert run(rows(TWO).replace(",a\n", ',"a\nb"\n'), "--done", "ok")[0] == 0


def test_a_row_with_a_comma_too_many_is_named():
    data = rows(fortnight()) + "900,2026-12-14,yes,Acme, Inc\n"
    code, out = run(data, "--done", "ok")
    assert code == 1 and "1 rows have more cells than the header" in out and "56 rows from 2026-12-08" in out, out
    assert run(rows(fortnight()).replace(",a\n", ",a,,\n"), "--done", "ok")[0] == 0


def test_an_empty_day_in_a_short_file_is_not_called_whole():
    code, out = run(rows(fortnight(skip=(10,))), "--done", "ok")
    assert code == 1 and "No empty day" not in out and "Thu 2026-12-10: 0 rows" in out, out
    code, out = run(rows(fortnight(skip=(5, 6, 12, 13))), "--done", "ok")
    assert code == 0 and "No empty day" in out, out
