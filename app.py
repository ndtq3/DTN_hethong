from flask import Flask, request, redirect, session
import sqlite3
import datetime

app = Flask(__name__)
app.secret_key = "123456"
DB = "database.db"

# ================= DATABASE =================
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS submissions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ten TEXT,
        email TEXT,
        hoat_dong TEXT,
        noi_dung TEXT,
        link TEXT,
        thoi_gian_nop TEXT,
        trang_thai TEXT,
        diem REAL,
        nhan_xet TEXT,
        tinh_trang TEXT,
        ten_phoi_hop TEXT,
        vai_tro TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()

# ================= ADMIN ACCOUNTS =================
admins = {
    "admin1": "123",
    "admin2": "456"
}

# ================= LOGIN =================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pw = request.form["password"]

        if user in admins and admins[user] == pw:
            session["admin"] = user
            return redirect("/admin")
        else:
            return "Sai tài khoản hoặc mật khẩu"

    return """
    <h2>Admin Login</h2>
    <form method="post">
        Username:<br><input name="username"><br>
        Password:<br><input type="password" name="password"><br><br>
        <button type="submit">Login</button>
    </form>
    """

# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/login")

# ================= TRANG NỘP =================
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("""
            INSERT INTO submissions
            (ten,email,hoat_dong,noi_dung,link,thoi_gian_nop,trang_thai,tinh_trang,ten_phoi_hop,vai_tro)
            VALUES (?,?,?,?,?,?,?,?,?,?)
        """, (
            request.form["ten"],
            request.form["email"],
            request.form["hoat_dong"],
            request.form["noi_dung"],
            request.form["link"],
            str(datetime.datetime.now()),
            "Chua cham",
            request.form.get("tinh_trang"),
            request.form.get("ten_phoi_hop"),
            request.form.get("vai_tro")
        ))
        conn.commit()
        conn.close()
        return "Nop thanh cong!"

    return """
    <h2>Nộp bài</h2>
    <form method="post">
        Tên:<br><input name="ten"><br>
        Email:<br><input name="email"><br>

        Hoạt động:<br>
        <select name="hoat_dong">
            <option>95 năm rực cháy khát vọng tuổi trẻ</option>
            <option>CTTN/MHGP</option>
            <option>Không gian học nhóm</option>
            <option>Tuổi trẻ Địa chất tự hào dưới cờ Đảng</option>
            <option>Bắt đầu/Chào mừng Tháng Thanh Niên</option>
            <option>Mở chuỗi/ repcap ra quân, set avt...</option>
            <option>Quốc tế phụ nữ 8/3</option>
            <option>Chương trình “Hành trình thanh niên theo dấu chân về nguồn”</option>
            <option>Thành lập 2 đội (dlsv,..)</option>
            <option>Giao lưu văn nghệ</option>
            <option>Workshop làm hoa - vòng tay</option>
            <option>Kêu gọi hưởng ứng “Giờ trái đất”</option>
            <option>Những câu chuyện “Thời Hoa Lửa”</option>
            <option>Tổ chức hoạt động “Thử thách 7 ngày sống xanh”</option>
            <option>Chuyên đề kỹ năng “Vững vàng báo cáo - Tự tin lan tỏa tri thức”</option>
            <option>Chủ nhật xanh</option>
            <option>Tham gia tốt Hội thi “Sáng mãi tên người”, năm 2026</option>
            <option>Buổi gặp mặt “Tiếp lửa truyền thống – Nối tiếp hành trình Tuổi trẻ”</option>
            <option>Giao lưu cầu lông</option>
            <option>Trắc nghiệm (bài truyền thông) Nghị Quyết 57</option>
            <option>Nghị Quyết 59</option>
            <option>Nghị Quyết 66</option>
            <option>Nghị Quyết 68</option>
            <option>Chào mừng 30 năm thành lập trường</option>
            <option>Tổng kết Tháng Thanh niên</option>
            <option>Khác (ghi tên hoạt động dưới phần điền link)</option>
            <option>Đề xuất, kiến nghị,...(về thành viên không tham gia, về hoạt động,...KÈM MINH CHỨNG) </option>
        </select><br>

        Nội dung:<br>
        <select name="noi_dung">
            <option>Bản kế hoạch</option>
            <option>Biểu mẫu (form, aloha, sheet,...)</option>
            <option>Canva, AI (poster, slide,...)</option>
            <option>Bài truyền thông (caption đăng bài truyền thông hoặc tổng kết)</option>
            <option>Dự trù kinh phí</option>
            <option>Hình ảnh (truyền thông)</option>
            <option>Video</option>
            <option>Kịch bản</option>
            <option>Văn bản gửi mail, tin nhắn,...</option>
            <option>Truyền thông vận động (kêu gọi tham gia, tương tác,...)</option>
            <option>Báo cáo tổng kết trên Masterplan</option>
            <option>Hình ảnh/ video sau chương trình</option>
            <option>Khác (ghi tên nội dung dưới phần điền link)</option>
            <option>Gặp vấn đề, khó khăn, có ý tưởng mới,...</option>
        </select><br>

         <b>Tình trạng làm việc:</b><br>
         <input type="radio" name="tinh_trang" value="Tu lam" checked> 1 mình tự làm<br>
         <input type="radio" name="tinh_trang" value="Nhieu nguoi"> Nhiều hơn 1 người<br><br>

         <div style="margin-left:30px;">
             Tên phối hợp:
             <input name="ten_phoi_hop">

             &nbsp;&nbsp;&nbsp;

             Vai trò:
             <select name="vai_tro">
                 <option>Chia đều việc</option>
                 <option>Hỗ trợ phần nhỏ dưới 20%</option>
                 <option>-</option>
             </select>
         </div><br><br>

        Link:<br><input name="link"><br><br>
        <button type="submit">Nộp</button>
    </form>
    <br>
    <a href="/login">Admin Login</a>
    """

# ================= ADMIN PAGE =================
@app.route("/admin")
def admin():
    if "admin" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM submissions")
    rows = c.fetchall()
    conn.close()

    table = ""
    for r in rows:
        color = "#ffd6d6" if r[7] == "Chua cham" else "#d6ffd6"
        table += f"""
        <tr style="background:{color}">
            <td>{r[0]}</td>
            <td>{r[1]}</td>
            <td>{r[3]}</td>
            <td><a href="{r[5]}" target="_blank">Xem Link</a></td>
            <td>{r[7]}</td>
            <td>{r[8]}</td>
            <td><a href="/detail/{r[0]}">Chi tiết</a></td>
        </tr>
        """

    return f"""
    <h2>Admin Panel ({session['admin']})</h2>
    <a href="/logout">Logout</a><br><br>

    <table border="1" cellpadding="5">
        <tr>
            <th>ID</th>
            <th>Tên</th>
            <th>Hoạt động</th>
            <th>Link</th>
            <th>Trạng thái</th>
            <th>Điểm</th>
            <th>Xem</th>
        </tr>
        {table}
    </table>
    """

# ================= DETAIL + CHẤM =================
@app.route("/detail/<int:id>", methods=["GET", "POST"])
def detail(id):
    if "admin" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    if request.method == "POST":
        diem = request.form["diem"]
        nhan_xet = request.form["nhan_xet"]

        c.execute("""
            UPDATE submissions
            SET diem=?, nhan_xet=?, trang_thai=?
            WHERE id=?
        """, (diem, nhan_xet, "Da cham", id))
        conn.commit()

    c.execute("SELECT * FROM submissions WHERE id=?", (id,))
    r = c.fetchone()
    conn.close()

    return f"""
    <h2>Chi tiết bài ID {id}</h2>
    Tên: {r[1]}<br>
    Email: {r[2]}<br>
    Hoạt động: {r[3]}<br>
    Nội dung: {r[4]}<br>
    Link: <a href="{r[5]}" target="_blank">{r[5]}</a><br>
    Trạng thái: {r[7]}<br><br>

    <b>Tình trạng:</b> {r[10]}<br>
    <b>Tên phối hợp:</b> {r[11] if r[11] else ''}<br>
    <b>Vai trò:</b> {r[12] if r[12] else ''}<br><br>

    <hr>

    <b>Điểm:</b> {r[8] if r[8] else ''}<br>
    <b>Nhận xét:</b> {r[9] if r[9] else ''}<br><br>

    <h3>Chấm điểm</h3>
    <form method="post">
        Điểm:<br><input name="diem" required><br>
        Nhận xét:<br><textarea name="nhan_xet"></textarea><br><br>
        <button type="submit">Lưu</button>
    </form>

    <br><a href="/admin">Quay lại</a>
    """

    from flask import jsonify

@app.route("/api/data")
def api_data():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT hoat_dong, ten, thoi_gian_nop FROM submissions")
    rows = c.fetchall()
    conn.close()

    data = []
    for r in rows:
        data.append({
            "hoat_dong": r[0],
            "ten": r[1],
            "thoi_gian_nop": r[2]
        })

    return jsonify(data)

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
