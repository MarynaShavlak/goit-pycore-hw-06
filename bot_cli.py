from collections import UserDict
import re
from typing import List, Optional

class Field:
    """
    Base class for record fields.
    Stores a single value.
    """

    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    """
    Represents a contact name.
    Name cannot be empty.
    """

    def __init__(self, value: str):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        super().__init__(value)


class Phone(Field):
    """
    Represents a phone number.
    Must contain exactly 10 digits.
    """

    def __init__(self, value: str):
        if not re.fullmatch(r"\d{10}", value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)


class Record:
    """
    Represents a contact record.
    Stores a Name and a list of Phone objects.
    """

    def __init__(self, name: str):
        self.name: Name = Name(name)
        self.phones: List[Phone] = []

    def __str__(self) -> str:
        phones_str = "; ".join(map(str, self.phones))
        return f"Contact name: {self.name.value}, phones: {phones_str}"

    def add_phone(self, phone: str) -> str:
        """
        Adds a new phone number.

        Returns:
            Confirmation message.

        Raises:
            ValueError: If phone already exists or invalid format.
        """
        if self.find_phone(phone):
            raise ValueError("Phone already exists.")

        self.phones.append(Phone(phone))
        return f"Phone {phone} added to {self.name.value}."

    def remove_phone(self, phone: str) -> str:
        """
        Removes a phone number.

        Returns:
            Confirmation message.

        Raises:
            ValueError: If phone not found.
        """
        phone_obj = self.find_phone(phone)
        if not phone_obj:
            raise ValueError("Phone not found.")

        self.phones.remove(phone_obj)
        return f"Phone {phone} removed from {self.name.value}."

    def edit_phone(self, old_phone: str, new_phone: str) -> str:
        """
        Replaces an existing phone number with a new one.

        Returns:
            Confirmation message.

        Raises:
            ValueError: If old phone not found or new phone invalid.
        """
        phone_obj = self.find_phone(old_phone)
        if not phone_obj:
            raise ValueError("Old phone not found.")

        if self.find_phone(new_phone):
            raise ValueError("New phone already exists.")

        self.phones.remove(phone_obj)
        self.phones.append(Phone(new_phone))

        return f"Phone {old_phone} updated to {new_phone} for {self.name.value}."

    def find_phone(self, phone: str) -> Optional[Phone]:
        """
        Finds a phone number in the record.

        Returns:
            Phone object if found, otherwise None.
        """
        for p in self.phones:
            if p.value == phone:
                return p
        return None


class AddressBook(UserDict):
    """
    Manages a collection of contact records.
    """

    def __init__(self):
        super().__init__()
        self.data: dict[str, Record] = {}

    def add_record(self, record: Record) -> str:
        """
        Adds a new record to the address book.

        Returns:
            Confirmation message.

        Raises:
            ValueError: If contact already exists.
        """
        if record.name.value in self.data:
            raise ValueError("Contact already exists.")

        self.data[record.name.value] = record
        return f"Contact {record.name.value} added to the address book."

    def find(self, name: str) -> Optional[Record]:
        """
        Finds a contact by name.

        Returns:
            Record if found, otherwise None.
        """
        return self.data.get(name)

    def delete(self, name: str) -> str:
        """
        Deletes a contact by name.

        Returns:
            Confirmation message.

        Raises:
            ValueError: If contact not found.
        """
        if name not in self.data:
            raise ValueError("Contact not found.")

        del self.data[name]
        return f"Contact {name} has been deleted."

    def __str__(self) -> str:
        return "\n".join(map(str, self.data.values()))


if __name__ == "__main__":
    book = AddressBook()

    john_record = Record("John")
    print(john_record.add_phone("1234567890"))
    print(john_record.add_phone("5555555555"))
    print(book.add_record(john_record))

    jane_record = Record("Jane")
    print(jane_record.add_phone("9876543210"))
    print(book.add_record(jane_record))

    print("\nAll contacts:")
    print(book)

    john = book.find("John")
    if john:
        print(john.edit_phone("1234567890", "1112223333"))
        print(john)

        found_phone = john.find_phone("5555555555")
        print(f"Found phone: {found_phone}")

    print(book.delete("Jane"))