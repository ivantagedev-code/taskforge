from datetime import date
from project import is_valid_deadline, task_sort_key, get_status_text

def test_is_valid_deadline():
    assert is_valid_deadline("17-12-2026") == True
    assert is_valid_deadline("29-02-2028") == True

    assert is_valid_deadline("31-02-2027") == False
    assert is_valid_deadline("33-12-2026") == False
    assert is_valid_deadline("12-15-2027") == False

    assert is_valid_deadline("2026-12-16") == False
    assert is_valid_deadline("1-2-2027") == False
    assert is_valid_deadline("17/12/2026") == False

    assert is_valid_deadline("cat") == False
    assert is_valid_deadline("") == False

def test_task_sort_key():
    pending_early = {"deadline": "20-12-2026", "status": "pending", "priority": "medium"}    
    pending_late = {"deadline": "30-12-2026", "status": "pending", "priority": "medium"}
    done_early = {"deadline": "15-12-2026", "status": "completed", "priority": "medium"}
    high_late = {"deadline": "30-12-2026", "status": "pending", "priority": "high"}
    low_early = {"deadline": "20-12-2026", "status": "pending", "priority": "low"}

    assert task_sort_key(pending_early) < task_sort_key(pending_late)
    assert task_sort_key(pending_late) < task_sort_key(done_early)
    assert task_sort_key(high_late) < task_sort_key(low_early)

    tasks = [done_early, pending_late, pending_early]
    tasks.sort(key=task_sort_key)
    assert tasks == [pending_early, pending_late, done_early]

def test_get_status_text():
    today = date(2026, 12, 15)

    assert get_status_text("20-12-2026", "pending", today) == "5 day(s) left"
    assert get_status_text("16-12-2026", "pending", today) == "1 day(s) left"

    assert get_status_text("15-12-2026", "pending", today) == "Due today"

    assert get_status_text("10-12-2026", "pending", today) == "⚠ OVERDUE by 5 day(s)"
    assert get_status_text("14-12-2026", "pending", today) == "⚠ OVERDUE by 1 day(s)"

    assert get_status_text("10-12-2026", "completed", today) == "Done"
    assert get_status_text("20-12-2026", "completed", today) == "Done"

