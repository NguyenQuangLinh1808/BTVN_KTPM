import json

import pika

DON_GIA = 500_000
tong = {}
da_xu_ly = set()

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost", credentials=pika.PlainCredentials("linh", "linh")))
ch = conn.channel()
ch.exchange_declare("dang-ky", exchange_type="fanout")
queue = "hoc-phi"
ch.queue_declare(queue, durable=True)
ch.queue_bind(queue, "dang-ky")


def on_message(ch, method, props, body):
    tb = json.loads(body)
    if tb["ma_tb"] in da_xu_ly:
        print(f"Bỏ qua thông báo {tb['ma_tb']}: đã xử lý rồi")
    else:
        da_xu_ly.add(tb["ma_tb"])
        tien = tb["so_tin_chi"] * DON_GIA
        tong[tb["ma_sv"]] = tong.get(tb["ma_sv"], 0) + tien
        print(f"SV {tb['ma_sv']} + {tb['ma_mon']} {tb['so_tin_chi']} TC x {DON_GIA:,} = {tien:,} đ"
              f", tổng {tong[tb['ma_sv']]:,} đ")
    ch.basic_ack(method.delivery_tag)


ch.basic_consume(queue, on_message)
print(f"Học phí đang chờ thông báo trên queue {queue}")
try:
    ch.start_consuming()
except KeyboardInterrupt:
    pass
