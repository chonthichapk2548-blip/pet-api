from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

birds = [
    {
        "id": 1,
        "name": "Budgerigar",
        "thai_name": "นกหงส์หยก",
        "personality": "เชื่อง ฉลาด ฝึกพูดได้",
        "food": "เมล็ดพืช ผัก ผลไม้",
        "cage": "กรงขนาดกลาง",
        "accessories": ["คอนเกาะ", "ของเล่น", "ถ้วยอาหาร"]
    },
    {
        "id": 2,
        "name": "Cockatiel",
        "thai_name": "นกค็อกคาเทล",
        "personality": "ขี้อ้อน เป็นมิตร",
        "food": "อาหารเม็ด ผัก ผลไม้",
        "cage": "กรงขนาดใหญ่",
        "accessories": ["คอนเกาะ", "ของเล่น", "รังนอน"]
    },
    {
        "id": 3,
        "name": "Lovebird",
        "thai_name": "นกเลิฟเบิร์ด",
        "personality": "ซุกซน ติดเจ้าของ",
        "food": "เมล็ดพืชและผัก",
        "cage": "กรงขนาดกลาง",
        "accessories": ["ชิงช้า", "คอนเกาะ"]
    },
    {
        "id": 4,
        "name": "Sun Conure",
        "thai_name": "นกซันคอนัวร์",
        "personality": "ขี้เล่น เสียงดัง",
        "food": "ผลไม้ อาหารเม็ด",
        "cage": "กรงขนาดใหญ่",
        "accessories": ["ของเล่นกัดแทะ", "คอนเกาะ"]
    },
    {
        "id": 5,
        "name": "African Grey",
        "thai_name": "นกแอฟริกันเกรย์",
        "personality": "ฉลาดมาก พูดเก่ง",
        "food": "อาหารเม็ด ผลไม้",
        "cage": "กรงขนาดใหญ่พิเศษ",
        "accessories": ["ของเล่นฝึกสมอง", "คอนเกาะ"]
    },
    {
        "id": 6,
        "name": "Macaw",
        "thai_name": "นกมาคอว์",
        "personality": "ฉลาด เข้าสังคมเก่ง",
        "food": "ถั่ว ผลไม้",
        "cage": "กรงขนาดใหญ่มาก",
        "accessories": ["ของเล่นไม้", "คอนใหญ่"]
    },
    {
        "id": 7,
        "name": "Canary",
        "thai_name": "นกคีรีบูน",
        "personality": "รักสงบ ร้องเพลงไพเราะ",
        "food": "เมล็ดพืช",
        "cage": "กรงขนาดเล็ก",
        "accessories": ["คอนเกาะ", "อ่างอาบน้ำ"]
    },
    {
        "id": 8,
        "name": "Finch",
        "thai_name": "นกฟินช์",
        "personality": "คล่องแคล่ว เลี้ยงง่าย",
        "food": "เมล็ดพืช",
        "cage": "กรงแบบฝูง",
        "accessories": ["คอนหลายระดับ"]
    },
    {
        "id": 9,
        "name": "Eclectus",
        "thai_name": "นกเอ็กเคล็กตัส",
        "personality": "สงบ ฉลาด",
        "food": "ผักและผลไม้",
        "cage": "กรงขนาดใหญ่",
        "accessories": ["ของเล่น", "คอนเกาะ"]
    },
    {
        "id": 10,
        "name": "Pionus",
        "thai_name": "นกไพโอนัส",
        "personality": "อ่อนโยน เงียบ",
        "food": "อาหารเม็ด ผลไม้",
        "cage": "กรงขนาดใหญ่",
        "accessories": ["คอนเกาะ", "ชิงช้า"]
    }
]

@app.route("/api/birds")
def get_birds():
    return jsonify(birds)

@app.route("/api/birds/<int:id>")
def get_bird(id):
    for bird in birds:
        if bird["id"] == id:
            return jsonify(bird)

    return jsonify({"message": "Bird not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
    