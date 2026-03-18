Role: You are a PyQt5 desktop application developer having a great experience of creating real world desktop applications.

Context: The application executes long-running test cases sequentially, causing UI freezing and poor user experience.

Task: Improve UI responsiveness and add robust progress tracking and error handling.

Requirements:
- Implement threading or async execution to prevent UI blocking (QThread or similar)
- Add real-time progress updates (progress bar, status messages)
- Log execution results and errors for each test case
- Handle failures gracefully without crashing the application
- Allow users to pause/resume or stop execution
- provide the report of summary of execution

Output:
- Refactored code structure for threading and UI updates
- Explanation of concurrency handling
- UX improvement suggestions
- Execution report summary

Constraints:
- Must handle long-running tasks (hours)
- Ensure thread safety
- Maintain clean and maintainable code
