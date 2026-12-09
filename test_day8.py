import pytest
import day8
import itertools

def simulate_construction(starting_string, final):
    read_from_results = {}

    data = [c for c in starting_string]
    length = len(data)

    for block_size in itertools.count(start=1):
        start_index = block_size - 1
        # end_index is just after end!
        end_index = start_index + block_size

        for j in range(end_index - 1, start_index - 1, -1):
            read_from_results[len(data)] = j
            data.append(data[j])

            if len(data) == final:
                return data, read_from_results

def test_simulation():
    data, rf = simulate_construction("abcde", 68)

    pw = "".join(data[59:67])
    assert pw == "dceacbed"

def test_read_from():
    start = "abcde"
    data, rf = simulate_construction("abcde", 68)

    for key, ret in rf.items():
        assert ret == day8.read_from(len(start), key)

def test_build():
    pw = day8.build_password("abcde", 60, 8)

    assert pw == "dceacbed"

