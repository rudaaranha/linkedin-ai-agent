import pytest
from pydantic import ValidationError

from linkedin_ai_agent.domain.models import (
    ContentReview,
    ReviewCriteria,
)


def test_review_criteria_accepts_valid_scores():
    criteria = ReviewCriteria(
        relevance=9.0,
        clarity=8.0,
        quality=7.0,
        tone=8.0,
        originality=6.0,
    )

    assert criteria.relevance == 9.0
    assert criteria.originality == 6.0


def test_review_criteria_rejects_score_above_ten():
    with pytest.raises(ValidationError):
        ReviewCriteria(
            relevance=11.0,
            clarity=8.0,
            quality=7.0,
            tone=8.0,
            originality=6.0,
        )


def test_review_criteria_rejects_negative_score():
    with pytest.raises(ValidationError):
        ReviewCriteria(
            relevance=-1.0,
            clarity=8.0,
            quality=7.0,
            tone=8.0,
            originality=6.0,
        )


def test_content_review_calculates_average_score():
    review = ContentReview(
        criteria=ReviewCriteria(
            relevance=9.0,
            clarity=8.0,
            quality=5.0,
            tone=7.0,
            originality=5.0,
        ),
        passed=False,
        issues=["O conteúdo apresenta informações pouco aprofundadas."],
        suggestions=["Adicionar exemplos práticos."],
    )

    assert review.score == 6.8
    assert review.passed is False


def test_content_review_uses_empty_lists_by_default():
    review = ContentReview(
        criteria=ReviewCriteria(
            relevance=9.0,
            clarity=9.0,
            quality=9.0,
            tone=9.0,
            originality=9.0,
        ),
        passed=True,
    )

    assert review.issues == []
    assert review.suggestions == []
    assert review.score == 9.0
    assert review.reviewed_at is not None
