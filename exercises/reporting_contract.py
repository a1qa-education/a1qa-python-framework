from abc import ABC, abstractmethod


class IReportable(ABC):
    @abstractmethod
    def get_summary(self) -> str:
        """Return a summary of the reportable item."""
        pass

class BaseTestResult(IReportable):
    DEFAULT_ENVIRONMENT = "Staging"

    def __init__(self, name: str, duration: int):
        self.name = name
        self.duration = duration

    def format_duration(self, in_seconds: bool = False) -> str:
        if in_seconds:
            return f"{self.duration / 1000:.1f}s"

        return f"{self.duration}ms"

    @abstractmethod
    def get_summary(self) -> str:
        pass

class PassedTest(BaseTestResult):
    def __init__(self, name: str, duration: int):
        super().__init__(name, duration)

    def get_summary(self) -> str:
        return f"[PASS] {self.name} ({self.format_duration()})"


class FailedTest(BaseTestResult):
    def __init__(self, name: str, duration: int, error_message: str):
        super().__init__(name, duration)
        self.error_message = error_message

    def get_summary(self) -> str:
        return f"[FAIL] {self.name} - Error: {self.error_message}"

#1.5. Part D: polimorfism and types assertion
results: list[IReportable] = [
    PassedTest("Login test", 1200),
    FailedTest("Search test", 8500, "Element not found"),
    PassedTest("Checkout test", 3200),
]

for result in results:
    print(result.get_summary())

failure_count = 0

for result in results:
    if isinstance(result, FailedTest):
        print(f"Details of failure: {result.error_message}")
        failure_count += 1

print(f"Total failures: {failure_count}")

# Python defines abstract contracts using ABC and @abstractmethod.
