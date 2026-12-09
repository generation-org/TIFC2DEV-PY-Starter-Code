# test_social_media.py
# Test suite for social_media.py. Every test passes against the current code.

import pytest
from sample_posts import POSTS
from social_media import format_username, count_likes, filter_posts


# ─── format_username ─────────────────────────────────────────────────────────

def test_format_username_strips_and_lowercases():
    assert format_username("  Priya_K ") == "priya_k"

def test_format_username_already_lowercase():
    assert format_username("diego") == "diego"

def test_format_username_all_uppercase():
    assert format_username("SARA") == "sara"

def test_format_username_single_character():
    assert format_username("A") == "a"

def test_format_username_empty_string_raises():
    with pytest.raises(ValueError):
        format_username("")

def test_format_username_whitespace_only_raises():
    with pytest.raises(ValueError):
        format_username("   ")


# ─── count_likes ─────────────────────────────────────────────────────────────

def test_count_likes_returns_total_for_author_with_two_posts():
    assert count_likes(POSTS, "diego") == 20

def test_count_likes_returns_total_for_author_with_one_post():
    assert count_likes(POSTS, "sara") == 3

def test_count_likes_returns_zero_for_unknown_author():
    assert count_likes(POSTS, "unknown") == 0

def test_count_likes_returns_zero_for_empty_list():
    assert count_likes([], "diego") == 0

def test_count_likes_empty_username_raises():
    with pytest.raises(ValueError):
        count_likes(POSTS, "")

def test_count_likes_non_list_posts_raises():
    with pytest.raises(TypeError):
        count_likes("not a list", "diego")


# ─── filter_posts ─────────────────────────────────────────────────────────────

def test_filter_posts_capitalised_keyword_matches_all_cases():
    results = filter_posts(POSTS, "Flask")
    assert len(results) == 3

def test_filter_posts_lowercase_keyword_matches_mixed_case_body():
    results = filter_posts(POSTS, "flask")
    assert len(results) == 3

def test_filter_posts_uppercase_keyword_matches_lowercase_body():
    results = filter_posts(POSTS, "FLASK")
    assert len(results) == 3

def test_filter_posts_returns_correct_authors():
    results = filter_posts(POSTS, "flask")
    authors = [post["author"] for post in results]
    assert "diego" in authors
    assert "priya" in authors

def test_filter_posts_keyword_not_found_returns_empty_list():
    assert filter_posts(POSTS, "xyz") == []

def test_filter_posts_empty_keyword_raises():
    with pytest.raises(ValueError):
        filter_posts(POSTS, "")

def test_filter_posts_non_string_keyword_raises():
    with pytest.raises(TypeError):
        filter_posts(POSTS, 123)
