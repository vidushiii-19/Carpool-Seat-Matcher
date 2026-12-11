
class User:
    """Parent class for all users of the carpool system."""

    def __init__(self, name):
        self.__name = name

    # Getter for name
    @property
    def name(self):
        return self.__name

    # Method to be overridden by child classes
    def describe(self):
        return f"User Name: {self.__name}"


class Driver(User):
    """Driver can publish trips."""

    def __init__(self, name):
        super().__init__(name)

    # Overriding the parent class method
    def describe(self):
        return f"Driver Name: {self.name} | Role: Publishes trips"


class Rider(User):
    """Rider can book seats."""

    def __init__(self, name):
        super().__init__(name)

    # Overriding the parent class method
    def describe(self):
        return f"Rider Name: {self.name} | Role: Books seats"


# ---------- Testing ----------
if __name__ == "__main__":

    user1 = User("Teju")
    driver1 = Driver("Vidushi")
    rider1 = Rider("Revathi")

    print(user1.describe())
    print(driver1.describe())
    print(rider1.describe())
