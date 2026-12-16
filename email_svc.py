import json

import pika

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost", credentials=pika.PlainCredentials("linh", "linh")))
ch = conn.channel()
ch.exchange_declare("dang-ky", exchange_type="fanout")
queue = ch.queue_declare("", exclusive=True).method.queue
ch.queue_bind(queue, "dang-ky")


def on_message(ch, method, props, body):
    tb = json.loads(body)
    print(f"Đã gửi email cho SV {tb['ma_sv']}, môn {tb['ma_mon']}")


ch.basic_consume(queue, on_message, auto_ack=True)
print(f"Email đang chờ thông báo trên queue {queue}")
try:
    ch.start_consuming()
except KeyboardInterrupt:
    pass
