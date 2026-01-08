from flask import Flask, render_template,request
from flask_sqlalchemy import SQLAlchemy
# 플라스크 앱(서버) 생성
app = Flask(__name__)
# --- 1. DB 설정 ---
# 프로젝트 폴더에 'club.db'라는 파일로 DB를 만들겠다는 뜻
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///club.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# DB 객체 생성 (이 녀석이 파이썬과 SQL 사이의 통역사입니다)
db = SQLAlchemy(app)

# --- 2. 테이블(Model) 정의 ---
# 파이썬 클래스를 만들면 나중에 'member'라는 테이블이 생성됩니다.
class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)   # 고유 번호 (PK)
    name = db.Column(db.String(50), nullable=False) # 이름 (Not Null)
    role = db.Column(db.String(50), nullable=False) # 직책
    major = db.Column(db.String(50))                # 전공
    email = db.Column(db.String(100))               # 이메일

    # (옵션) 출력했을 때 보기 좋게 하는 함수
    def __repr__(self):
        return f'<Member {self.name}>'

# 1. 메인 페이지 라우팅 (주소창에 '/'를 쳤을 때)
@app.route('/') 
def home():
    # templates 폴더 안에 있는 'index.html'을 찾아서 보내줌
    return render_template('index.html')

# 2. 소개 페이지 라우팅 (주소창에 '/about'을 쳤을 때)
@app.route('/about')
def about():
    return render_template('about.html')

# 3. 로그인 페이지 라우팅 (GET: 화면 보여줘, POST: 로그인 시도해)
@app.route('/login', methods=['GET', 'POST']) 
def login():
    if request.method == 'POST':
        # 사용자가 입력한 데이터를 name으로 꺼내옵니다.
        user_id = request.form['userid']
        user_pw = request.form['userpw']
        
        # (임시) 터미널에 출력해서 확인해보기
        print(f"입력된 아이디: {user_id}")
        print(f"입력된 비번: {user_pw}")
        
        # 실제 로그인 로직은 나중에 DB 연결해서 구현
        return f"{user_id}님, 로그인 데이터가 서버에 잘 도착했습니다!"
        
    # GET 요청이면 그냥 로그인 화면을 보여줌
    return render_template('login.html')

# 4. 부원 명단 페이지 (데이터를 HTML로 넘겨주는 예제)
@app.route('/members')
def members():
    # [SQL 변환] SELECT * FROM member;
    # 모든 부원 정보를 리스트로 가져옵니다.
    member_list = Member.query.all()
    
    # HTML로 넘겨주는 건 똑같습니다!
    return render_template('members.html', members=member_list)



# 서버 실행 (debug=True로 하면 코드 수정 시 서버가 자동 재시작됨)
if __name__ == '__main__':
    # 서버 실행 전에 DB 테이블 생성하기
    with app.app_context():
        db.create_all()  # Member 클래스를 보고 테이블을 자동으로 만듭니다.
    
    app.run(debug=True)