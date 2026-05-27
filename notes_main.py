import sys
from PyQt5.QtWidgets import QApplication, QMessageBox, QInputDialog, QLineEdit, QListWidget, QTextEdit, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel
import json

#SECTION 1 - app
app = QApplication([])
window = QMainWindow()
window.setWindowTitle("Note editor")
window.resize(400, 300)

   #variables


#SECTION 2 - main layout
mainW = QWidget()
window.setCentralWidget(mainW)
lm = QHBoxLayout()
mainW.setLayout(lm)



#SECTION 3 sublayouts
sub1 = QVBoxLayout()
lm.addLayout(sub1)
sub2 = QVBoxLayout()
lm.addLayout(sub2)

textEdit = QTextEdit()
sub1.addWidget(textEdit)


label1 = QLabel("List of notes")
listNotes = QListWidget()
line1 = QHBoxLayout()
button1 = QPushButton("CREATE note")
button2 = QPushButton("DELETE note")
line1.addWidget(button1)
line1.addWidget(button2)
label4 = QPushButton("SAVE note")

label5 = QLabel("List of tags")
label6 = QListWidget()
label7 = QLineEdit()
line2 = QHBoxLayout()
button3 = QPushButton("ADD to note")
button4 = QPushButton("UNTAG from note")
line2.addWidget(button3)
line2.addWidget(button4)
label8 = QPushButton("SEARCH notes by tag")

sub2.addWidget(label1)
sub2.addWidget(listNotes)
sub2.addLayout(line1)
sub2.addWidget(label4)
sub2.addWidget(label5)
sub2.addWidget(label6)
sub2.addWidget(label7)
sub2.addLayout(line2)
sub2.addWidget(label8)



#SECTION 4 - functions
def c():
    QMessageBox.information(None, "NOTICE", "You clicked a button with <u><b>no functionality</b></u>!")
def err():
    QMessageBox.warning(None, "ERROR", "This button is <u><b>broken</b></u>! <i>The function for this button cannot be activated due to an error</i>.")


def createNote():
    try:
        nn, ok = QInputDialog.getText(window, "ADD NOTE", "Name of the note:")
        if ok and nn != "":
            notes[nn] = {"text":""}
            listNotes.addItem(nn)
            print(f'Note "{nn}" is added')
    except: err()
def showNote():
    try:
        key = listNotes.selectedItems()[0].text()
        textEdit.setText(notes[key]["text"])
        print(f"Showing note: {key}")
    except: err()

def saveNote():
    try:
        if listNotes.selectedItems():
            key = listNotes.selectedItems()[0].text()
            notes[key]["text"] = textEdit.toPlainText()

            with open("notes_data.json", "w", encoding="utf-8") as f:
                json.dump(notes, f, sort_keys=True, ensure_ascii=False, indent=4)

            print(f'Note "{key}" has been saved.')
            QMessageBox.about(window, "Saved", f'Note "<i><b>{key}</b></i>" has been saved!')
    except: err()

def deleteNote():
    try:
        if listNotes.selectedItems():
            key = listNotes.selectedItems()[0].text()
            del notes[key]
            listNotes.clear()
            textEdit.clear()
            listNotes.addItems(notes.keys())
            with open("notes_data.json", "w") as f:
                json.dump(notes, f, sort_keys=True, ensure_ascii=False)
            print(f'Note "{key}" has been removed')
    except: err()




# load existing notes if available
try:
    with open("notes_data.json", "r", encoding="utf-8") as f:
        notes = json.load(f)
        listNotes.addItems(notes.keys())
except:
    notes = {}

button1.clicked.connect(createNote)
button2.clicked.connect(deleteNote)
button3.clicked.connect(c)
button4.clicked.connect(c)
label4.clicked.connect(saveNote)
label8.clicked.connect(c)

window.show()
app.exec()