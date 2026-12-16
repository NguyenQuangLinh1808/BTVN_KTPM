import json

import pika

mon = {}

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost", credentials=pika.PlainCredentials("linh", "linh")))
ch = conn.channel()
ch.exchange_declare("dang-ky", exchange_type="fanout")
queue = ch.queue_declare("", exclusive=True).method.queue
ch.queue_bind(queue, "dang-ky")


def on_message(ch, method, props, body):
    tb = json.loads(body)
    mon.setdefault(tb["ma_sv"], []).append(tb["ma_mon"])
    print(f"TKB SV {tb['ma_sv']}: {', '.join(mon[tb['ma_sv']])}")


ch.basic_consume(queue, on_message, auto_ack=True)
print(f"TKB đang chờ thông báo trên queue {queue}")
try:
    ch.start_consuming()
except KeyboardInterrupt:
    pass