import sys
import random
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox
)
from PySide6.QtCore import Qt
from word import load_vocabulary


class QuizApp(QWidget):
    def __init__(self, vocabulary_file_list):
        super().__init__()
        self.words = sum([load_vocabulary(vocabulary_file) for vocabulary_file in vocabulary_file_list], [])
        self.current_word = None
        self.translation_direction = "en-nl"  # or "nl-en"
        self.word_type_filter = "all"

        self.setWindowTitle("Dutch Vocabulary Quiz 🇳🇱")
        self.setGeometry(300, 200, 450, 250)
        self.init_ui()

        self.next_word()

    def init_ui(self):
        layout = QVBoxLayout()

        self.direction_label = QLabel("Translate: English → Dutch", alignment=Qt.AlignCenter)
        layout.addWidget(self.direction_label)

        self.word_label = QLabel("", alignment=Qt.AlignCenter)
        self.word_label.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(self.word_label)

        self.answer_input = QLineEdit()
        self.answer_input.setPlaceholderText("Type your answer here...")
        self.answer_input.returnPressed.connect(self.check_answer)
        layout.addWidget(self.answer_input)

        # Feedback label
        self.feedback_label = QLabel("", alignment=Qt.AlignCenter)
        layout.addWidget(self.feedback_label)

        # Buttons
        btn_layout = QHBoxLayout()

        self.submit_button = QPushButton("Submit")
        self.submit_button.clicked.connect(self.check_answer)
        btn_layout.addWidget(self.submit_button)

        self.next_button = QPushButton("Next")
        self.next_button.clicked.connect(self.next_word)
        btn_layout.addWidget(self.next_button)

        layout.addLayout(btn_layout)

        # Direction toggle
        self.toggle_button = QPushButton("Switch Direction")
        self.toggle_button.clicked.connect(self.toggle_direction)
        layout.addWidget(self.toggle_button)

        # Word type filter
        self.type_selector = QComboBox()
        self.type_selector.addItems(["all", "verb", "noun", "adjective", "collocation", "other"])
        self.type_selector.currentTextChanged.connect(self.set_word_type_filter)
        layout.addWidget(self.type_selector)

        self.setLayout(layout)

    def set_word_type_filter(self, new_type):
        self.word_type_filter = new_type
        self.next_word()

    def toggle_direction(self):
        if self.translation_direction == "en-nl":
            self.translation_direction = "nl-en"
            self.direction_label.setText("Translate: Dutch → English")
        else:
            self.translation_direction = "en-nl"
            self.direction_label.setText("Translate: English → Dutch")
        self.next_word()

    def get_filtered_words(self):
        if self.word_type_filter == "all":
            return [w for w in self.words if w.correct_count < 7]
        else:
            return [w for w in self.words if w.word_type == self.word_type_filter and w.correct_count < 7]

    def next_word(self):
        remaining = self.get_filtered_words()
        if not remaining:
            QMessageBox.information(self, "Finished 🎉", "You have mastered all words 7 times!")
            self.close()
            return

        total_weight = sum(w.prob_weight for w in remaining)
        pick = random.uniform(0, total_weight)
        upto = 0
        for w in remaining:
            if upto + w.prob_weight >= pick:
                self.current_word = w
                break
            upto += w.prob_weight

        if self.translation_direction == "en-nl":
            self.word_label.setText(self.current_word.en)
        else:
            self.word_label.setText(self.current_word.nl)

        self.answer_input.clear()
        # self.feedback_label.setText("")


    def check_answer(self):
        if not self.current_word:
            return

        user_input = self.answer_input.text().strip().lower()
        correct = (
            user_input == self.current_word.nl.lower()
            if self.translation_direction == "en-nl"
            else user_input == self.current_word.en.lower()
        )

        if correct:
            self.feedback_label.setText("✅ Correct!")
            self.feedback_label.setStyleSheet("color: green; font-weight: bold;")
            self.current_word.correct_count += 1
            self.current_word.prob_weight *= 0.7  # lower chance next time
        else:
            self.feedback_label.setText(f"❌ Incorrect! Correct answer: "
                                        f"{self.current_word.nl if self.translation_direction == 'en-nl' else self.current_word.en}")
            self.feedback_label.setStyleSheet("color: red; font-weight: bold;")
            self.current_word.prob_weight *= 1.4  # increase chance

        self.next_word()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QuizApp(['A2_hoofdstuk5_vocabulary.toml'])
    window.show()
    sys.exit(app.exec())
