from conftest import run_notebook

NB = "practice_lap_analyzer.ipynb"


def driver(*laps):
    """One driver with the given lap times."""
    return run_notebook(NB, ["1", str(len(laps)), "Driver A", *map(str, laps)])


def result_row(out):
    line = next(l for l in out.splitlines() if l.startswith("1.   Driver A"))
    _, _, _, total, average, rating = line.split(None, 5)
    return float(total), float(average), rating


def test_excellent_fastest_lap_candidate():
    out = driver(72, 74, 73)
    assert result_row(out) == (219.0, 73.0, "Excellent")
    assert "Fastest Lap: 72.00 seconds" in out
    assert "Recognition: Fastest Lap Candidate" in out


def test_fastest_exactly_73_is_consistent_performer():
    out = driver(73, 74)
    assert result_row(out) == (147.0, 73.5, "Excellent")
    assert "Recognition: Consistent Performer" in out


def test_average_75_is_good():
    out = driver(75, 75)
    assert result_row(out)[2] == "Good"
    assert "Recognition" not in out


def test_average_80_needs_improvement():
    assert result_row(driver(80, 80))[2] == "Needs Improvement"


def test_fastest_found_in_middle():
    assert "Fastest Lap: 71.00 seconds" in driver(74, 71, 76)


def test_inputs_are_validated():
    out = run_notebook(NB, ["0", "1", "-1", "1", "Driver A", "0", "72"])
    assert out.count("Invalid input! Enter a positive number.") == 2
    assert out.count("Invalid lap time! Enter a positive value.") == 1
    assert result_row(out) == (72.0, 72.0, "Excellent")


def test_summary_counts():
    out = run_notebook(NB, ["2", "3", "Hana", "72", "74", "73", "Jason", "78", "79", "80"])
    assert "Total Drivers            : 2" in out
    assert "Total Laps Completed     : 6" in out
    assert "Excellent Drivers        : 1" in out
    assert "Good Drivers             : 1" in out
    assert "Needs Improvement        : 0" in out
    assert out.rstrip().endswith("End program....")
