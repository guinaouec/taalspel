# file: training_present_perfect.py

import sys
import random
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
)
from PySide6.QtCore import QTimer
from verb import Verb, IrregularVerb, load_verbs

MAX_CORRECT = 2

PRONOUNS = ["ik","je","jij","u","hij","zij","we","wij","jullie","zij"]

class PastPerfectGame(QWidget):
    def __init__(self, verbs):
        super().__init__()
        self.setWindowTitle("Dutch Past Perfect Quiz")
        self.verbs_all = verbs
        self.score = 0
        self.total = 0
        self.current_verb = None
        self.current_pronoun = None
        self.irregular_only = False

        # Track correct count per verb
        self.verb_stats = {v.infinitive: {"correct":0, "weight":1.0} for v in verbs}

        # Layout
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.info_label = QLabel("Enter the past perfect (voltooid tegenwoordige tijd) form:")
        self.layout.addWidget(self.info_label)

        self.question_label = QLabel("")
        self.layout.addWidget(self.question_label)

        self.input_line = QLineEdit()
        self.layout.addWidget(self.input_line)

        self.submit_btn = QPushButton("Submit")
        self.submit_btn.clicked.connect(self.check_answer)
        self.layout.addWidget(self.submit_btn)

        self.toggle_irregular_btn = QPushButton("Irregular Only: OFF")
        self.toggle_irregular_btn.setCheckable(True)
        self.toggle_irregular_btn.clicked.connect(self.toggle_irregular_only)
        self.layout.addWidget(self.toggle_irregular_btn)

        self.feedback_label = QLabel("")
        self.layout.addWidget(self.feedback_label)

        self.next_question()

    def toggle_irregular_only(self):
        self.irregular_only = self.toggle_irregular_btn.isChecked()
        self.toggle_irregular_btn.setText(f"Irregular Only: {'ON' if self.irregular_only else 'OFF'}")
        self.next_question()

    def next_question(self):
        # Filter verbs based on irregular_only
        available_verbs = [v for v in self.verbs_all if not self.irregular_only or isinstance(v, IrregularVerb)]
        # Remove verbs answered correctly 7 times
        available_verbs = [v for v in available_verbs if self.verb_stats[v.infinitive]["correct"] < MAX_CORRECT]

        if not available_verbs:
            QMessageBox.information(self, f"Game Over", f"All verbs answered correctly {MAX_CORRECT} times! Game finished.")
            self.close()
            return

        # Weighted random selection
        total_weight = sum(self.verb_stats[v.infinitive]["weight"] for v in available_verbs)
        r = random.uniform(0, total_weight)
        upto = 0
        for v in available_verbs:
            w = self.verb_stats[v.infinitive]["weight"]
            if upto + w >= r:
                self.current_verb = v
                break
            upto += w

        self.current_pronoun = random.choice(PRONOUNS)
        self.question_label.setText(f"{self.current_pronoun.capitalize()} ... ({self.current_verb.english})?")
        self.input_line.clear()
        self.input_line.setStyleSheet("")  # reset background color

    def check_answer(self):
        user_input = self.input_line.text().strip()
        correct = self.current_verb.past_perfect(self.current_pronoun)
        verb_info = self.verb_stats[self.current_verb.infinitive]

        if user_input == correct:
            self.feedback_label.setText(f"✅ Correct! {correct}")
            self.feedback_label.setStyleSheet("color: green; font-weight: bold;")
            self.input_line.setStyleSheet("background-color: #d4ffd4")  # light green
            self.score += 1
            verb_info["correct"] += 1
            verb_info["weight"] = max(0.1, verb_info["weight"] * 0.7)
        else:
            self.feedback_label.setText(f"❌ Incorrect. Correct: {correct}")
            self.feedback_label.setStyleSheet("color: red; font-weight: bold;")
            self.input_line.setStyleSheet("background-color: #ffd4d4")  # light red
            verb_info["weight"] = min(5.0, verb_info["weight"] * 1.5)

        self.total += 1

        # Delay moving to the next question so feedback is visible
        QTimer.singleShot(1500, self.next_question)


class PresentPerfectGame(QWidget):
    def __init__(self, verbs):
        super().__init__()
        self.setWindowTitle("Dutch Present Perfect Quiz")
        self.verbs_all = verbs
        self.score = 0
        self.total = 0
        self.current_verb = None
        self.current_pronoun = None
        self.irregular_only = False

        # Track correct count per verb
        self.verb_stats = {v.infinitive: {"correct":0, "weight":1.0} for v in verbs}

        # Layout
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.info_label = QLabel("Enter the present perfect (voltooid tegenwoordige tijd) form:")
        self.layout.addWidget(self.info_label)

        self.question_label = QLabel("")
        self.layout.addWidget(self.question_label)

        self.input_line = QLineEdit()
        self.layout.addWidget(self.input_line)

        # Connect Enter/Return key to check_answer
        self.input_line.returnPressed.connect(self.check_answer)

        self.submit_btn = QPushButton("Submit")
        self.submit_btn.clicked.connect(self.check_answer)
        self.layout.addWidget(self.submit_btn)

        self.toggle_irregular_btn = QPushButton("Irregular Only: OFF")
        self.toggle_irregular_btn.setCheckable(True)
        self.toggle_irregular_btn.clicked.connect(self.toggle_irregular_only)
        self.layout.addWidget(self.toggle_irregular_btn)

        self.feedback_label = QLabel("")
        self.layout.addWidget(self.feedback_label)

        self.next_question()

    def toggle_irregular_only(self):
        self.irregular_only = self.toggle_irregular_btn.isChecked()
        self.toggle_irregular_btn.setText(f"Irregular Only: {'ON' if self.irregular_only else 'OFF'}")
        self.next_question()

    def next_question(self):
        # Filter verbs based on irregular_only
        available_verbs = [v for v in self.verbs_all if not self.irregular_only or isinstance(v, IrregularVerb)]
        # Remove verbs answered correctly 7 times
        available_verbs = [v for v in available_verbs if self.verb_stats[v.infinitive]["correct"] < MAX_CORRECT]

        if not available_verbs:
            QMessageBox.information(self, "Game Over", "All verbs answered correctly 7 times! Game finished.")
            self.close()
            return

        # Weighted random selection
        total_weight = sum(self.verb_stats[v.infinitive]["weight"] for v in available_verbs)
        r = random.uniform(0, total_weight)
        upto = 0
        for v in available_verbs:
            w = self.verb_stats[v.infinitive]["weight"]
            if upto + w >= r:
                self.current_verb = v
                break
            upto += w

        self.current_pronoun = random.choice(PRONOUNS)
        self.question_label.setText(f"{self.current_pronoun.capitalize()} ... ({self.current_verb.english})?")
        self.input_line.clear()
        self.input_line.setStyleSheet("")  # reset background color

    def check_answer(self):
        user_input = self.input_line.text().strip()
        correct = self.current_verb.present_perfect(self.current_pronoun)
        verb_info = self.verb_stats[self.current_verb.infinitive]

        if user_input == correct:
            self.feedback_label.setText(f"✅ Correct! {correct}")
            self.feedback_label.setStyleSheet("color: green; font-weight: bold;")
            self.input_line.setStyleSheet("background-color: #d4ffd4")  # light green
            self.score += 1
            verb_info["correct"] += 1
            verb_info["weight"] = max(0.1, verb_info["weight"] * 0.7)
        else:
            self.feedback_label.setText(f"❌ Incorrect. Correct: {correct}")
            self.feedback_label.setStyleSheet("color: red; font-weight: bold;")
            self.input_line.setStyleSheet("background-color: #ffd4d4")  # light red
            verb_info["weight"] = min(5.0, verb_info["weight"] * 1.5)

        self.total += 1
        # QTimer.singleShot(1500, self.next_question)
        self.next_question()


if __name__ == "__main__":
    verbs = load_verbs("A2_irregular_past_participle.toml") + load_verbs("A2_regular_verbs.toml")
    app = QApplication(sys.argv)
    window = PresentPerfectGame(verbs)
    window.resize(500, 250)
    window.show()
    sys.exit(app.exec())
