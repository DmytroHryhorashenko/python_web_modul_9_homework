from mongoengine import Document, StringField, ListField, ReferenceField, BooleanField, EmailField

class Author(Document):
    fullname = StringField(required=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()


class Quote(Document):
    tags = ListField(StringField())
    author = ReferenceField(Author, required=True)
    quote = StringField(required=True)


class Contact(Document):
    fullname = StringField(required=True)
    email = EmailField(required=True)
    phone = StringField()
    preferred = StringField(choices=["email", "sms"], default="email")
    sent = BooleanField(default=False)