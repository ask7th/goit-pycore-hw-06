from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if len(str(value)) != 10 or not value.isdigit():
            raise ValueError("Phone should contain 10 dig")
        
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))
    
    def find_phone(self, phone):
        return next((p for p in self.phones if p.value == phone), "Contact not found.")
    
    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)
        if phone:
            index = self.phones.index(phone)
            self.phones[index] = Phone(new_phone)
            return "Contact updated."
        
        return "Contact not found."
    
    def remove_phone(self, phone_remove):
        phone = self.find_phone(phone_remove)
        if phone:
            self.phones.remove(phone)
            return "Contact removed."
        
        return "Contact not found."

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def __init__(self):
        self.data = {}

    def add_record(self, record):
        self.data[record.name.value] = record
    
    def find(self, name):
        record = self.data.get(name)
        if record:
            return record
        
        return "Name not found."
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return "Name deleted."
        
        return "Name not found."
