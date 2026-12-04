import os
import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

#----=> where is the project fill----#
#ده الجزاء البيدور علي الفلدر الخاص بالمشروع و يحطه في ملف الداتا بيز 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "atlas.db")


# 1 => Database
class Database:

    #preparing before using 
    #من اول هنا التجهيز لبدايه الكود 

    def __init__(self, path): #path هي مسار ملف الداتا بيز 
        #self يعني انا بقوله انا عايز العنصر ده بالتحديد بنده عليه 
        self.conn = sqlite3.connect(path)
        self.conn.execute("PRAGMA foreign_keys = on")
        self.cursor = self.conn.cursor()
        self.create_tables()
        self.seed_data()


        #الداله السوؤله عن بناء هيكل الجداول 
    def create_tables(self): #=> الميسود ال انا عملتها جوه الكلاس عشان اقسم الجداول 
        #=> self هي البتنخلين اقدر استدعي الاوبجكت جوه الداله 


#-------استخجدمت ميسود الكرزر عشان تكون هي الوسيط بيني و بين الداتا بيز و اي تغير هعمله في الكود لازم يعدي علي الكرزر الاول------#
#-------الاكسكيوت هي امر التنفيذ بتاعي البيخلي الكرزر ينفذ كل الاوامر بتعتي --------#
#-------سيلف بكتبها عشان استدعي الاوبجكت نفسه ال انا علمته فوق في سطر create tables ------#

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS companies (
        company_id INTEGER PRIMARY KEY, name TEXT UNIQUE, country TEXT,
        founded_year INTEGER)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS categories (
                category_id INTEGER PRIMARY KEY, name TEXT UNIQUE)""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS tools (
            tool_id INTEGER PRIMARY KEY, name TEXT UNIQUE, description TEXT,
            is_free INTEGER, category_id INTEGER, company_id INTEGER, 
            FOREIGN KEY (category_id) REFERENCES categories(category_id), 
            FOREIGN KEY (company_id) REFERENCES companies(company_id))""")
        self.conn.commit() #=> السطر ده هو المسؤول عن ربط او عمل كونيكنت بين الجدول العملته فوق و الداتا بيز و و بيحفظ التغيرات دي من خلال ميسود الكوميت 


#-----الداله المتخزن فيها البيانات بتعتي-----#


#=> عشان نعمل قايمه التصنيفات بتعتنا بدل ما نعمل لوب عدد مرات كتير و نزود اسطر في الكود استخدمنا ميسود executemany 
#=> و عملت جواها لوب و قولتله اينسرت اور ايجنور عشان لو في بيانات كانت موجوده قبل مده ميعملش ايرور مني 
    def seed_data(self):
        cats = ["chat and writing", "Images", "video", "design","productivity", "coding","Research","Audio"]
        self.cursor.executemany("INSERT OR IGNORE INTO categories (name) VALUES(?)", [(c,) for c in cats]) 
        self.cursor.executemany(
            "INSERT OR IGNORE INTO companies (name, country, founded_year) VALUES (?,?,?)",
            [("OpenAI","USA",2015), ("Google","USA",1998), ("Meta","USA",2004),
            ("Anthropic","USA",2021), ("Microsoft","USA",1975), ("Midjourney","USA",2021),
            ("Canva","Australia",2013), ("Notion","USA",2013), ("Perplexity","USA",2022)])
    
        self.conn.commit()

# => دي الداله البضيف من خلالهاالادوات بتعتي 
#=> لازم اكتب سيلف جوه قوسين الداله دول عشان اغربط كل حاجه ببعض و الانتربيرتر يفهم اني عايز دي لان دي ميسود جوه الكلاس نفسه فا لازم اعرفها للنتر بريتر لاني لو عملت رن منغيرها هيضرب ايرور 
    def add_tool(self, name, description, is_free, category_id, company_id):
        self.cursor.execute(
            "INSERT INTO tools (name, description, is_free, category_id, company_id) "
            "VALUES (?,?,?,?,?)",
            (name, description, is_free, category_id, company_id))
        self.conn.commit()


#-------الداله المسؤوله عن الادوات و تصنيفاتها و هي بتعملي وظيفتين في نفس الوقت بتعرض الادوات في الشاشه الخارجيه بدون فلتر و الادوات بعد ما بفلترها 
    def get_tools(self, category_id=None): #=> عمتل هنا يساوي لا شئ عشان اول ما المشتخدم يكون عايز الادوات منغير فلتر بيتبعت للداتا بيز الداله فارغه عشان تعرضها منغير فلتر 
        query = """SELECT tools.tool_id, tools.name, categories.name, companies.name, tools.is_free
        FROM tools JOIN categories ON tools.category_id = categories.category_id
        JOIN companies ON tools.company_id = companies.company_id"""
#-------عملت شرط اني لو كاتجري اد فارغ يعرض كل التصنيفات و الموجوده في الكيوري 
        if category_id is None:
            self.cursor.execute(query)
#------و عملت الاليس هنا عشان الميتخدم لو دخل رقم التصنيف يعرضله التصنيف بتاعه بس و عملتها في شكل تبل عشان سكول ليت مش بتقبل غير ان المتغير يكون في ليست او تبل         
        else:
            self.cursor.execute(query + " WHERE tools.category_id = ?", (category_id,))
        return self.cursor.fetchall()  #=> استخدمت ميسود fetchall عشان هي الهتجيب الصفوف المتخزنه في الكرزر و تعرضها لي عن طريق ال ريتيرن 
#-------استخدمت الريتيرن مره واحده جوا الداله دي  في اخر سطر عشان اطبق مبدا dry و اني مككرش الكود اكتر من مره 


#------داله الحذف و هي بتحذف بناء علي الايد المستخدم هيدخله و عملتهال في تبل عشان نفس لسبب الفات -------#
    def delete_tool(self, tool_id):
        self.cursor.execute("DELETE FROM tools WHERE tool_id = ?",(tool_id,))
        self.conn.commit()
#------هي دي الداله البتعرضلي في التصنيفات في الدروب داون ويندو علي الشاشه و بتاخد الاي دي بتاع التصنيف ده و تروح توديه لقاعده البيانات عشان يتعرض في الاخر التصنيف نفسه 
    def get_categories(self):
        self.cursor.execute("SELECT category_id, name FROM categories")
        return self.cursor.fetchall()
#------نفس الوظيفه الداله الفاتت 
    def get_companies(self):
        self.cursor.execute("SELECT company_id, name FROM companies")
        return self.cursor.fetchall()



# 2 => Screen
class AtlasApp:
    #=> الجزء ده ال انا بعرف في اوبجكت قاعدة البيانات و الروتت بتاع الشاشه للكلاس بتاعي و عرفتهم بسيلف عشان اي اضافه هعملها في الشكل تتضاف علي طول في الشاشه
    def __init__(self, root, db): 
        self.root = root 
        self.db = db

        self.root.title("AI Atlas") #=> الميسود البغير بيها عنوان الصفحه 
        self.root.state("zoomed") #=> ميسودبتخليني اول ما ادوس رن الشاشه تفتح ي الوضع الكامل 
        self.root.configure(bg="#A12D2D") #=> لون الخلفيه 
        self.selected_category = None #=> دي الذاكره المؤقته البتسجل المستخدم واقف علي انهي تصنيف و بتكون صفر عشان هي دلوقتي المستخدم لسه مخترش تصنيف 
        self.build_sidebar() #=> داله البتظهر القايمه الجانبيه 
        #=> ده الصندوق بتاعي او الفرام البجهز في الطبخه بتعتي 
        self.main = Frame(self.root, bg="#6987d1")
        self.main.pack(side=RIGHT, fill=BOTH, expand=True) #=> right عشان اخلي الفريم يلزق في ناحيه اليمنين fill دي عشان اخليه يملي الجهاتين , expand عشان اخلي يملي كل الفرغات 
        self.build_form() #=> دي الداله بتعتي بتبمني الحقول بتعت الادخال 
        self.build_table() #=> الداله البتبني الجدول الفارغ
        self.load_tools() #=> الداله البتروح تنده علي الادوات من قاعده البيانات و تعرضها في الشاشه 

#=> داله بناء الجدول الفارغ 
    def build_table(self):
        style = ttk.Style() #=> اوبجكت الاستيل بتاعي الهصمم و الون بيه العناصر بتعتي من ttk
        style.theme_use("clam") #=> ثيم كلام استخدته عشان يكون مرن معايا واقدر اعدل بسهوله في الالوان 
        style.configure("Treeview", rowheight=28, font=("Arial", 11)) #=> ده البظبط بيه حجم و المسافه بين الكلام في الجدول نفسه 
        style.configure("Treeview.Heading", font=("Arial", 11, "bold"), #ده السطر ل انا بظط بيه الهيدينج بتاع الجدول و لعنوين 
                background="#1e2235", foreground="white")
        cols = ("id","name","category","company","free") #=> دي التبل بتعتي البنيت منها الاعمده في الجدول 
        self.tree = ttk.Treeview(self.main, columns=cols, show="headings")#=> كان لازم اعمل شو للهيد عشان يعرضلي الاعمده بتعتي بس منغي زياده فارغه 
        for col in cols: #=> عملت اللوب دي عشان اعرض العنون الهيظهر علي كل عمود للمستخدم 
            self.tree.heading(col, text=col.capitalize())#=> استخدمت ميسود الكبيتاليز عشان في عرض الاسامي علي الجدول تتعرض بحرف كبيتال من كل اسم 
        self.tree.pack(fill=BOTH, expand=True, padx=10, pady=10)#=> ده السطر الاساسي البيعرض لي كل الاعمده بتعتي و يخليها تتملي من اليمين و الشمال 
        self.tree.tag_configure("odd", background="#8F9FF0")

#-----داله تحديث الجدول-----#
    def load_tools(self):
        for row in self.tree.get_children(): #=> دي الداله البتعرضلي كل صف في الجدول 
            self.tree.delete(row)#=> هي دي البتلف علي الصفوف القديمه و تمسحها 

        for i, t in enumerate(self.db.get_tools(self.selected_category)):#=> استخدمت enumerate عشان هي التديني رقم العدات و البيانات بتعت الاداه 
            free = "Yes" if t[4] == 1 else "No" #=> ده شرط عملته عشان في سيكول ليت نا معنديش بوليان ترو و فولس فا عملت بيقول لو الاده مجانيه يبقا 1 و لو مدوعه هيبقا صفر 
            self.tree.insert("", END, values=(t[0],t[1],t[2],t[3], free)) #=> سطر الطباعه عنطريق الانسيرت 

    def build_form(self):
        #=> الصندوق الصغير بتاعي الهيتعرض في حقول الادخال و الاخراج 
        frame = Frame(self.main, bg="#f4f6fb")
        frame.pack(pady=10)
        #=> استخدمت الليبل عشان ده هو الهيعرض لي النص في كل الصفوف و الاعمده 
#=> ده الجزء البيعملي حقل الادخال نفسه و جانبه مربع الانتري 
        Label(frame, text="Name",bg="#f4f6fb").grid(row=0, column=0, padx=5, )
        self.name_entry = Entry(frame)
        self.name_entry.grid(row=0, column=1, padx=5)

        Label(frame, text="Description", bg="#f4f6fb").grid(row=0, column=2, padx=5 )
        self.desc_entry = Entry(frame)
        self.desc_entry.grid(row=0, column=3, padx=5)
#=> ده بالبيجبلي قوايم التصنيفات من الداتا بيز و يعملها سيف في الكلاس 
        self.categories = self.db.get_categories()
        self.companies = self.db.get_companies()
#=> ده الجزء الخاص بعرض الكومبو بوكس للشركات 
        Label(frame, text="Category",bg="#f4f6fb").grid(row=1, column=0, padx=5, pady=5)
        self.category_box = ttk.Combobox(frame, values=[c[1] for c in self.categories], state="readonly") #=> بعمل فور لوب عشان يعرض لي القوايم بتعتي و بقوله يجيب لي العنصر رقم واحد بس 
        self.category_box.grid(row=1, column=1)

        Label(frame, text="Company", bg="#f4f6fb").grid(row=1, column=2, padx=5,)
        self.company_box = ttk.Combobox(frame, values=[c[1] for c in self.companies], state="readonly")
        self.company_box.grid(row=1, column=3)

        self.free_var = IntVar()
        Checkbutton(frame, text="Free", variable=self.free_var).grid(row=1, column=4)

        Button(frame, text="Add", command=self.on_add).grid(row=2, column=1, pady=8)
        Button(frame, text="Delete", command=self.on_delete).grid(row=2, column=2)

    def on_add(self):
        name = self.name_entry.get().strip()
        cat_index = self.category_box.current()
        comp_index = self.company_box.current()
        if not name or cat_index == -1 or comp_index == -1:
            messagebox.showwarning("Missing data", "Fill name, category and company")
            return
        try:
            self.db.add_tool(name, self.desc_entry.get(), self.free_var.get(),
                            self.categories[cat_index][0], self.companies[comp_index][0])
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "This tool already exists")
            return
        self.load_tools()

    def on_delete(self): 
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No selection", "Select a tool first")
            return
        tool_id = self.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Confirm", "Delete this tool?"):
            self.db.delete_tool(tool_id)
            self.load_tools()

    def build_sidebar(self):
        sidebar = Frame(self.root, bg="#1e2235", width=200)
        sidebar.pack(side=LEFT, fill=Y)
        Label(sidebar, text="AI Atlas", font=("Arial", 18, "bold"),
            bg="#1e2235", fg="white").pack(pady=20)
        Button(sidebar, text="All Tools", bg="#1e2235", fg="white",
            relief=FLAT, anchor="w", padx=20, font=("Arial", 11),
            command=lambda: self.filter_by_category(None)).pack(fill=X, pady=2)
        for cat_id, cat_name in self.db.get_categories():
            Button(sidebar, text=cat_name, bg="#1e2235", fg="white",
                relief=FLAT, anchor="w", padx=20, font=("Arial", 11),
                command=lambda cid=cat_id: self.filter_by_category(cid)).pack(fill=X, pady=2)

    def filter_by_category(self, category_id):
        self.selected_category = category_id
        self.load_tools()



# 3 => starting 
if __name__ == "__main__":  #=> طتبت السطر ده عشان لما اعمل رن للكود اخلي المين بتساوي النام لان بيثون عنده متغير خاص بيه امه نام و بيخليه تلقائي يساوي المين 
    # => سبب اني استخدمته عشان احمي البياناتا بتعتي ان اي حد تاني يقدر يخش عليها و يفتحها 
    root = Tk() #=> ده السطر المسؤول عن عؤرض نافذه التشغيل في مكتبته تيكنتر و هي فاصيه لسه بس نا عملت الديزين فا هيعرضها بالتصميم مش هتكون فارغه
    db = Database(DB_PATH) #=> ده اوبجيكت عملته من كلاس الداتا بيز عشان عشان اوصل الداتابيز بالكلاس نفسه ال انا عملته ليها فوق 
    AtlasApp(root, db) #=> هنا عمات اوبجيكت من كلاس الاتلس اب نفسه و دخلتله اوبجكت الداتابيز اللسه عامله عشان الواجهه تكون مرتبطه بالداتا بيز و اوبجيكت ال ت ك عشان التصميم بتاعي 
    #=> ده كله عشان حاجاتين مهمين 
    #1- اني افصل الداتا بيز عن الواجهه 
    #2 و لو حصل اي مشكله في الاوجهه اقدر اعدلها بسهوله منغير اي تعديل علي اكواد الداتنا بيز 
    root.mainloop() #=> دي الحلقه التكراريه اليتخلي النالفذه بتعتي تفضل مفتوحه و متقفلش غير لما انا ادوس اكس بنفسي 











