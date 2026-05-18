💰 Wallet CLI System (Python OOP Project)

This repository documents my progress in mastering Python OOP and backend-style application development by building a CLI-based Wallet Management System. The project simulates real-world financial operations such as deposits, withdrawals, and transaction history tracking using object-oriented programming.

The system is designed using a layered backend architecture approach, separating data models, business logic, and user interface.

🚀 Project Overview

The Wallet CLI System allows users to:

Create wallets with an initial balance
Deposit money into a wallet
Withdraw money safely with validation
View wallet balance
View transaction history
Interact through a command-line interface (CLI)

This project focuses on building backend-style thinking using Python OOP concepts and service-layer architecture.

🧠 Concepts Learned
1. Object-Oriented Programming (OOP)
Classes & Objects: Creating reusable blueprint (Wallet class)
Encapsulation: Protecting sensitive data using __balance
Methods: Defining behaviors like deposit, withdraw
State Management: Tracking wallet balance and history

2. Service Layer Architecture
Introduced a WalletService layer to manage business logic
Separation of responsibilities:
Model → data structure (Wallet)
Service → business logic (WalletService)
CLI → user interaction (main.py)
Centralized wallet operations instead of direct access

3. Data Structures
Lists: Used to store multiple wallet objects in memory
Strings: Used for transaction history logs

4. Control Flow
if / elif / else for menu handling and validation
while loop for continuous CLI system
Input handling using input() for user interaction

5. Functions & Modularity
Breaking logic into reusable service methods:
create_wallet()
find_wallet()
deposit()
withdraw()
get_history()

6. System Design Thinking
Separation of concerns:
Wallet class → core data + behavior
WalletService → business logic layer
main.py → user interface layer
Avoided duplicated logic by centralizing operations in service layer

7. Error Handling & Validation
Prevented invalid deposits and withdrawals
Handled missing wallets safely
Returned meaningful messages instead of crashing program

🛠️ Features
💼 Wallet System
Create multiple wallets with owner name
Store wallets in memory using a list

💰 Transactions
Deposit money safely with validation
Withdraw money with balance checking
Automatic transaction logging

📊 Tracking
Transaction history per wallet
Secure balance retrieval

🖥️ CLI Interface
Menu-driven system for user interaction
Continuous loop until user exits