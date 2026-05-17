import pika

import connect
from models import Contact

def send_email_stub(email):
    print(f"Email sent to {email}")


def callback(ch, method, properties, body):
    contact_id = body.decode()
    contact = Contact.objects(id=contact_id).first()

    if contact and not contact.sent:
        send_email_stub(contact.email)
        contact.update(set__sent=True)


connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connection.channel()

channel.queue_declare(
    queue="email_queue",
    durable=True,
    exclusive=False,
    auto_delete=False
)
channel.basic_consume(queue="email_queue", on_message_callback=callback, auto_ack=True)

print("Email consumer started...")
channel.start_consuming()