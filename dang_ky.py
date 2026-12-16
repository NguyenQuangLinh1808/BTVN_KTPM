import argparse
import json
import uuid
from pathlib import Path

import pika

LOG = Path(__file__).with_name("da_gui.jsonl")

p = argparse.ArgumentParser()
p.add_argument("ma_sv", nargs="?")
p.add_argument("ma_mon", nargs="?")
p.add_argument("so_tin_chi", nargs="?", type=int)
p.add_argument("--gui-lai", nargs="?", const="", metavar="MA_TB")
args = p.parse_args()

if args.gui_lai is not None:
    cu = [json.loads(line) for line in LOG.read_text(encoding="utf-8").splitlines()] if LOG.exists() else []
    tb = next((t for t in reversed(cu) if args.gui_lai in ("", t["ma_tb"])), None)
    if tb is None:
        p.error("không tìm thấy thông báo cũ")
else:
    if not (args.ma_sv and args.ma_mon and args.so_tin_chi):
        p.error("cần ma_sv ma_mon so_tin_chi")
    tb = {"ma_tb": uuid.uuid4().hex[:8], "ma_sv": args.ma_sv,
          "ma_mon": args.ma_mon, "so_tin_chi": args.so_tin_chi}
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(tb, ensure_ascii=False) + "\n")

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost", credentials=pika.PlainCredentials("linh", "linh")))
ch = conn.channel()
ch.exchange_declare("dang-ky", exchange_type="fanout")
ch.basic_publish("dang-ky", "", json.dumps(tb, ensure_ascii=False).encode(),
                 pika.BasicProperties(delivery_mode=pika.DeliveryMode.Persistent))
print(("Gửi lại: " if args.gui_lai is not None else "Đã gửi: ") + json.dumps(tb, ensure_ascii=False))
conn.close()
