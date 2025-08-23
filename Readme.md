# 🧮 Tkinter Calculator

A simple GUI-based calculator built using Python's Tkinter library. This project demonstrates basic arithmetic operations and GUI layout management with a sleek black-and-green theme.

## 🚀 Features

- Digit buttons (0–9)
- Arithmetic operations: Addition, Subtraction, Multiplication, Division
- Clear and Backspace functionality
- Styled interface with custom colors and fonts
- Entry field for displaying input and results

## 🖥️ Interface

- **Theme**: Black background with Limegreen text
- **Layout**: Absolute positioning using `.place()` for each widget
- **Font**: Bold Arial for the title label

## 🧠 How It Works

- Each digit button appends its value to the entry field.
- Operation buttons store the first operand and the operation type.
- Pressing `=` computes the result using the stored operand and the current input.
- `Clear` wipes the entry field.
- `Backspace` removes the last character from the entry.

## 📦 Run the App

```bash
python calculator.py