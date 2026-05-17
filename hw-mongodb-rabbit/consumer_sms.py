import pika

import connect
from models import Contact

def send_sms_stub(phone):
    print(f"SMS sent to {phone}")


def callback(ch, method, properties, body):
    contact_id = body.decode()
    contact = Contact.objects(id=contact_id).first()

    if contact and not contact.sent:
        send_sms_stub(contact.phone)
        contact.update(set__sent=True)


connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connection.channel()

channel.queue_declare(
    queue="sms_queue",
    durable=True,
    exclusive=False,
    auto_delete=False
)
channel.basic_consume(queue="sms_queue", on_message_callback=callback, auto_ack=True)

print("SMS consumer started...")
channel.start_consuming()