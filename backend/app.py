import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# =====================================================================
# DILARANG MENGUBAH ATAU MENG-HARDCODE BAGIAN INI!
# =====================================================================
# Sistem akan otomatis membaca Environment Variables dari Azure ACI.
# Jika kalian menulis nama langsung di sini, nilai otomatis dipotong.
nama_owner = os.environ.get('NAMA_PRAKTIKAN', 'Misterius')
nim_owner = os.environ.get('NIM_PRAKTIKAN', '00000000')
# =====================================================================

# =====================================================================
# TEMA: Katalog Koleksi Konsol Gaming
# =====================================================================
katalog_data = {
    "judul_katalog": f"Koleksi Konsol Gaming - {nama_owner}",
    "pemilik": nama_owner,
    "nim": nim_owner,
    "deskripsi": "Katalog koleksi konsol gaming dari berbagai generasi dan platform.",
    "items": [
        {
            "nama": "Nintendo Switch OLED",
            "platform": "Nintendo",
            "tahun": 2021,
            "status": "Dimiliki"
        },
        {
            "nama": "PlayStation 5",
            "platform": "Sony",
            "tahun": 2020,
            "status": "Wishlist"
        },
        {
            "nama": "PlayStation Portable (PSP-3000)",
            "platform": "Sony",
            "tahun": 2008,
            "status": "Dimiliki"
        },
        {
            "nama": "Nintendo DS Lite",
            "platform": "Nintendo",
            "tahun": 2006,
            "status": "Dimiliki"
        },
        {
            "nama": "PlayStation Vita",
            "platform": "Sony",
            "tahun": 2011,
            "status": "Wishlist"
        },
        {
            "nama": "Nintendo 3DS XL",
            "platform": "Nintendo",
            "tahun": 2012,
            "status": "Dimiliki"
        }
    ]
}

@app.route('/api/info', methods=['GET'])
def get_info():
    return jsonify(katalog_data)

@app.route('/api/add-item', methods=['POST'])
def add_item():
    data = request.json
    new_item = data.get('item')
    if new_item:
        if isinstance(new_item, dict):
            katalog_data["items"].append(new_item)
        else:
            katalog_data["items"].append({
                "nama": new_item,
                "platform": data.get('platform', 'Unknown'),
                "tahun": data.get('tahun', 0),
                "status": data.get('status', 'Wishlist')
            })
        return jsonify({
            "message": "Konsol berhasil ditambahkan ke katalog!",
            "items": katalog_data["items"]
        }), 201
    return jsonify({"error": "Data tidak valid"}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
