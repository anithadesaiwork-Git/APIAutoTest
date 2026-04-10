# APIAutoTest
🚀 API Automation Framework (Todo App):  
A SDET Framework built with Python and Pytest for validating RESTful APIs. This project implements the Page Object Model (POM) pattern to ensure scalability, maintainability, and clean code separation.

-🛠 Tech Stack  
Language: Python 3.13+  
Testing Framework: Pytest  
HTTP Client: Requests  
Data Generation: uuid for dynamic test data isolation.

-🏗 Framework Architecture:  
The project is structured to separate test logic from API implementation:  
todo_api.py: API Wrapper/Page Object containing endpoint definitions and HTTP methods.  
conftest.py: Contains global fixtures for API initialization and automatic test data setup.  
test_todo.py: High-level functional tests with clean assertions.  


