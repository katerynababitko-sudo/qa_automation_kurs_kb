class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, department):
        Employee.__init__(self, name, salary)
        self.department = department


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        Employee.__init__(self, name, salary)
        self.programming_language = programming_language


class TeamLead(Manager, Developer):
    def __init__(self, name, salary, department, programming_language, team_size):
        Manager.__init__(self, name, salary, department)
        Developer.__init__(self, name, salary, programming_language)
        self.team_size = team_size


team_lead_1 = TeamLead(
    name="Test_name_1",
    salary=10_000,
    department="test_department_1",
    programming_language="test_programming_language_1",
    team_size=10,
)

print(f"Language {team_lead_1.programming_language}, Size {team_lead_1.team_size}")
