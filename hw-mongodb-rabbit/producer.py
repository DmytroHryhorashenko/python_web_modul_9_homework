import pika
from faker import Faker

import connect
from models import Contact

fake = Faker()

connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connection.channel()

channel.queue_declare(
    queue="email_queue",
    durable=True,
    exclusive=False,
    auto_delete=False
)
channel.queue_declare(
    queue="sms_queue",
    durable=True,
    exclusive=False,
    auto_delete=False
)

def create_contacts(n=10):
    for _ in range(n):
        contact = Contact(
            fullname=fake.name(),
            email=fake.email(),
            phone=fake.phone_number(),
            preferred=fake.random_element(["email", "sms"])
        ).save()

        queue = "email_queue" if contact.preferred == "email" else "sms_queue"

        channel.basic_publish(
            exchange="",
            routing_key=queue,
            body=str(contact.id)
        )


if __name__ == "__main__":
    create_contacts(20)
    print("Contacts sent to queues")
    connection.close()