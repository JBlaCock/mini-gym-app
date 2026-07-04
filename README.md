# Mini Gym App

## Overview

Mini Gym App is a Python application that manages clients, trainers, and training sessions. The project demonstrates object-oriented design, business rule enforcement, JSON persistence, logging, custom exceptions, and automated testing using pytest.

The primary goal of the project was to practice professional software engineering workflows rather than simply build an application. Development followed a ticket-based workflow, with each feature implemented on its own Git branch, reviewed, tested, and merged into the main branch.

The project also focuses on writing clean, maintainable, and well-tested code while reinforcing industry practices such as version control, modular architecture, serialization, and type hints.

## Features

- Add clients, trainers, and training sessions.
- Assign trainers to clients.
- Assign training sessions to clients.
- Save and load application data using JSON serialization.
- Restore relationships between clients, trainers, and sessions after loading.
- Enforce business rules using validation and custom exceptions.
- Log key application events and provide automated tests using `pytest`.

## Installation
1. Clone the repository.
2. Navigate to the repository directory.
3. Ensure Python 3.11.1 is installed.
4. No additional dependencies are required.

## Usage
Once in the project directory, run:

```bash
python app.py
```

## Project Structure

```text
|-- data/
|-- models/
|-- services/
|-- tests/
`-- utils/
```

### Folder Descriptions

- **data/** – Stores persisted application data in JSON format.
- **models/** – Defines the application's domain models (Client, Trainer, and Session).
- **services/** – Contains business logic, storage, and custom exceptions.
- **tests/** – Contains automated tests for business logic, logging, serialization, and storage.
- **utils/** – Contains utility modules such as logging configuration.

## Storage

Application data is persisted in JSON format using the `services/storage.py` module. The `save_gym()` function serializes the `GymManager` and its related objects into dictionaries before writing them to a JSON file. The `load_gym()` function reconstructs the objects and restores the relationships between clients, trainers, and sessions when the data is loaded. 

## Testing

The project uses `pytest` for automated unit testing. Tests cover business rules, serialization, logging, lookups, and custom exceptions. The test suite helps ensure the application remains stable as new features are added and verifies that business rules are enforced correctly.

## Future Improvements

- Richer command-line interface.
- Database persistence instead of JSON.
- Additional business rules.
- Expanded test coverage.