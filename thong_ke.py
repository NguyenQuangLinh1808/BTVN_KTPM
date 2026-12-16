import json

import pika

si_so = {}

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost", credentials=pika.PlainCredentials("linh", "linh")))
ch = conn.channel()
ch.exchange_declare("dang-ky", exchange_type="fanout")
queue = ch.queue_declare("", exclusive=True).method.queue
ch.queue_bind(queue, "dang-ky")


def on_message(ch, method, props, body):
    tb = json.loads(body)
    si_so.setdefault(tb["ma_mon"], set()).add(tb["ma_sv"])
    print("Sĩ số: " + ", ".join(f"{m} = {len(s)}" for m, s in sorted(si_so.items())))


ch.basic_consume(queue, on_message, auto_ack=True)
print(f"Thống kê đang chờ thông báo trên queue {queue}")
try:
    ch.start_consuming()
except KeyboardInterrupt:
    pass
