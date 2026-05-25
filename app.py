from flask import Flask, jsonify
from flask_cors import CORS  # 单独从 flask_cors 导入
app = Flask(__name__)
CORS(app)  # 解决跨域，前端直接能访问

# 漫画数据（这里就是后端数据库）
comic_data = [
    {
        "id": "group1",
        "title": "fine相关",
        "cover": "../pic/11.jpg",
        "comics": [
            {"link": "qiren.html", "image": "../pic/qiren/u.jpg", "title": "被爱的零酱（五奇人本）涉和夏目篇"}
        ]
    },
    {
        "id": "group2",
        "title": "Trickstar 日常小剧场",
        "cover": "../pic/5.jpg",
        "comics": []
    },
    {
        "id": "group3",
        "title": "Eden 日常小剧场",
        "cover": "../pic/1.jpg",
        "comics": []
    },
    {
        "id": "group4",
        "title": "Knights 日常小剧场",
        "cover": "../pic/2.jpg",
        "comics": []
    },
    {
        "id": "group5",
        "title": "Switch 日常小剧场",
        "cover": "../pic/3.jpg",
        "comics": []
    },
    {
        "id": "group6",
        "title": "流星队 日常小剧场",
        "cover": "../pic/4.jpg",
        "comics": []
    },
    {
        "id": "group7",
        "title": "Valkyrie 日常小剧场",
        "cover": "../pic/10.jpg",
        "comics": []
    },
    {
        "id": "group8",
        "title": "Alkaloid 日常小剧场",
        "cover": "../pic/8.jpg",
        "comics": []
    },
    {
        "id": "group9",
        "title": "2wink 日常小剧场",
        "cover": "../pic/9.jpg",
        "comics": []
    },
    {
        "id": "group10",
        "title": "红月 日常小剧场",
        "cover": "../pic/6.jpg",
        "comics": []
    },
    {
        "id": "group11",
        "title": "MaM 日常小剧场",
        "cover": "../pic/12.jpg",
        "comics": []
    },
    {
        "id": "group12",
        "title": "Crazy：B 日常小剧场",
        "cover": "../pic/13.jpg",
        "comics": []
    },
    {
        "id": "group13",
        "title": "Rabbits 日常小剧场",
        "cover": "../pic/14.jpg",
        "comics": []
    },
    {
        "id": "group14",
        "title": "Undead 日常小剧场",
        "cover": "../pic/7.jpg",
        "comics": []
    },
    {
        "id": "group15",
        "title": "其他篇",
        "cover": "../pic/15.jpg",
        "comics": []
    }
]

# 后端接口：给前端返回漫画数据
@app.route('/api/comics')
def get_comics():
    return jsonify(comic_data)

if __name__ == '__main__':
    app.run(debug=True)