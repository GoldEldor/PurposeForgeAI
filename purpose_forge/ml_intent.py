"""A tiny, dependency-free Multinomial Naive Bayes intent learner."""

import math
import re
from collections import Counter, defaultdict
from typing import Iterable, List, Tuple


def tokenize(text: str) -> List[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


class NaiveBayesIntentClassifier:
    """Learns intent labels from example sentences using word frequencies."""

    def __init__(self, min_confidence: float = 0.42) -> None:
        self.min_confidence = min_confidence
        self._word_counts = defaultdict(Counter)
        self._class_counts = Counter()
        self._vocabulary = set()
        self._trained = False

    def fit(self, examples: Iterable[Tuple[str, str]]) -> None:
        self._word_counts.clear()
        self._class_counts.clear()
        self._vocabulary.clear()

        for sentence, label in examples:
            words = tokenize(sentence)
            if not words:
                continue
            self._class_counts[label] += 1
            self._word_counts[label].update(words)
            self._vocabulary.update(words)

        if not self._class_counts:
            raise ValueError("Training requires at least one labelled sentence.")
        self._trained = True

    def predict(self, sentence: str) -> str:
        if not self._trained:
            raise RuntimeError("Train the classifier before making predictions.")

        words = tokenize(sentence)
        if not words:
            return "fallback"

        total_examples = sum(self._class_counts.values())
        vocabulary_size = max(1, len(self._vocabulary))
        scores = {}

        for label, class_count in self._class_counts.items():
            word_total = sum(self._word_counts[label].values())
            score = math.log(class_count / total_examples)
            for word in words:
                count = self._word_counts[label][word]
                score += math.log((count + 1) / (word_total + vocabulary_size))
            scores[label] = score

        # Convert log scores to normalized probabilities without overflow.
        highest = max(scores.values())
        exp_scores = {label: math.exp(value - highest) for label, value in scores.items()}
        denominator = sum(exp_scores.values())
        label, probability = max(
            ((key, value / denominator) for key, value in exp_scores.items()),
            key=lambda item: item[1],
        )
        return label if probability >= self.min_confidence else "fallback"


TRAINING_EXAMPLES = [
    ("hello", "greeting"), ("hi there", "greeting"),
    ("hey how are you", "greeting"), ("good morning", "greeting"),
    ("hello assistant", "greeting"), ("hiya", "greeting"),
    ("help", "help"), ("show me your commands", "help"),
    ("what can you do", "help"), ("how do I use you", "help"),
    ("give me some help", "help"), ("list your abilities", "help"),
    ("who are you", "identity"), ("what is your name", "identity"),
    ("tell me about yourself", "identity"), ("are you a bot", "identity"),
    ("what should I call you", "identity"), ("introduce yourself", "identity"),
    ("what time is it", "datetime"), ("tell me the date", "datetime"),
    ("what is today's date", "datetime"), ("show the current time", "datetime"),
    ("which day is it", "datetime"), ("give me the current date and time", "datetime"),
    ("remember what I said", "memory"), ("what did I say earlier", "memory"),
    ("recall our conversation", "memory"), ("do you remember me", "memory"),
    ("repeat my previous message", "memory"), ("what was my last message", "memory"),
]


def build_intent_classifier() -> NaiveBayesIntentClassifier:
    """Create and train the prototype's intent model from its labelled examples."""
    classifier = NaiveBayesIntentClassifier()
    classifier.fit(TRAINING_EXAMPLES)
    return classifier
