from flask import Flask, render_template

myapp = Flask(__name__)

products = [
    {"id": 1,
     "name": "Headphones",
     "price": 5599.99,
     "description": "หูฟังไร้สาย คุณภาพสูงสำหรับประสบการณ์เสียงที่สมจริง",
     "image": "images/headphone.png",
     "category": "Accessory",
     "stock": 15,
     "detail": "หูฟังไร้สายคุณภาพสูงสำหรับประสบการณ์เสียงที่สมจริง"
     },
    {"id": 2,
         "name": "Laptop",
         "price": 25300,
         "description": "โน้ตบุ๊กประสิทธิภาพสูงสำหรับการทำงานและความบันเทิง",
         "image": "images/notebook.png",
         "category": "Computer",
         "stock": 10,
         "detail": "โน้ตบุ๊กประสิทธิภาพสูงสำหรับการทำงานและความบันเทิง"
    },
    {"id": 3,
         "name": "Smartphone samsung",
         "price": 18900,
         "description": "สมาร์ทโฟนแบรนด์ Samsung คุณภาพสูงสำหรับประสบการณ์การใช้งานที่ยอดเยี่ยม",
         "image": "images/smartphone.png",
         "category": "Mobile",
         "stock": 0,
         "detail": "สมาร์ทโฟนแบรนด์ Samsung คุณภาพสูงสำหรับประสบการณ์การใช้งานที่ยอดเยี่ยม"
        },
    {"id": 4,
         "name": "Smartwatch",
         "price": 12000,
         "description": "นาฬิกาอัจฉริยะ คุณภาพสูงสำหรับประสบการณ์การใช้งานที่ยอดเยี่ยม",
         "image": "images/smartwatch.png",
         "category": "Accessory",
         "stock": 15,
         0-"detail": "นาฬิกาอัจฉริยะ คุณภาพสูงสำหรับประสบการณ์การใช้งานที่ยอดเยี่ยม"
            },
]





@myapp.route("/")
def index():

    return render_template("index.html", products=products)


if __name__ == '__main__':
    myapp.run(debug=True)