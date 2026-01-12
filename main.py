"""
키워드 검색량 조회 GUI 프로그램
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox, ttk
import tkinter as tk
import pandas as pd
import os
import json
from datetime import datetime
from typing import List, Dict
from naver_api import NaverSearchAdAPI
import threading


class KeywordSearchApp(ctk.CTk):
    """키워드 검색량 조회 애플리케이션"""

    def __init__(self):
        super().__init__()

        # 윈도우 설정
        self.title("키워드 검색량 조회")
        self.geometry("1200x800")

        # 테마 설정
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # API 인스턴스
        self.api = None
        self.load_api_config()

        # UI 구성
        self.setup_ui()

    def load_api_config(self):
        """API 설정 로드"""
        if os.path.exists("config.json"):
            self.api = NaverSearchAdAPI.load_config()
            if self.api:
                print("API 설정 로드 완료")
        else:
            print("config.json 파일이 없습니다. config.example.json을 참고하여 생성해주세요.")

    def setup_ui(self):
        """UI 구성"""
        # 그리드 설정
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # 상단 프레임 (제목 및 API 상태)
        self.create_header()

        # 메인 프레임
        self.create_main_frame()

        # 하단 프레임 (버튼)
        self.create_button_frame()

        # 결과 테이블 프레임
        self.create_result_frame()

    def create_header(self):
        """헤더 생성"""
        header_frame = ctk.CTkFrame(self)
        header_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")

        # 제목
        title_label = ctk.CTkLabel(
            header_frame,
            text="네이버 키워드 검색량 조회",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=10)

        # API 상태
        api_status = "API 연결됨" if self.api else "API 미연결"
        status_color = "green" if self.api else "red"
        self.status_label = ctk.CTkLabel(
            header_frame,
            text=f"상태: {api_status}",
            font=ctk.CTkFont(size=14),
            text_color=status_color
        )
        self.status_label.pack(side="right", padx=20, pady=10)

        # API 설정 버튼
        config_btn = ctk.CTkButton(
            header_frame,
            text="API 설정",
            command=self.open_config_dialog,
            width=100
        )
        config_btn.pack(side="right", padx=10, pady=10)

    def create_main_frame(self):
        """메인 입력 프레임 생성"""
        main_frame = ctk.CTkFrame(self)
        main_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure(1, weight=1)

        # 탭 뷰
        self.tabview = ctk.CTkTabview(main_frame)
        self.tabview.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        # 탭 1: 텍스트 입력
        self.tab_text = self.tabview.add("텍스트 입력")
        self.create_text_input_tab()

        # 탭 2: 파일 업로드
        self.tab_file = self.tabview.add("파일 업로드")
        self.create_file_upload_tab()

    def create_text_input_tab(self):
        """텍스트 입력 탭 생성"""
        self.tab_text.grid_columnconfigure(0, weight=1)
        self.tab_text.grid_rowconfigure(1, weight=1)

        # 안내 레이블
        info_label = ctk.CTkLabel(
            self.tab_text,
            text="키워드를 한 줄에 하나씩 입력하세요. (복사-붙여넣기 가능)",
            font=ctk.CTkFont(size=12)
        )
        info_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")

        # 텍스트 입력 영역
        self.text_input = ctk.CTkTextbox(
            self.tab_text,
            font=ctk.CTkFont(size=12),
            wrap="word"
        )
        self.text_input.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        # 샘플 텍스트
        sample_text = "Python\nJava\nJavaScript\nC++\nReact"
        self.text_input.insert("1.0", sample_text)

    def create_file_upload_tab(self):
        """파일 업로드 탭 생성"""
        self.tab_file.grid_columnconfigure(0, weight=1)
        self.tab_file.grid_rowconfigure(2, weight=1)

        # 안내 레이블
        info_label = ctk.CTkLabel(
            self.tab_file,
            text="Excel(.xlsx) 또는 CSV 파일을 업로드하세요. 첫 번째 열이 키워드로 인식됩니다.",
            font=ctk.CTkFont(size=12)
        )
        info_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")

        # 파일 선택 버튼
        file_btn_frame = ctk.CTkFrame(self.tab_file)
        file_btn_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

        self.file_label = ctk.CTkLabel(
            file_btn_frame,
            text="선택된 파일: 없음",
            font=ctk.CTkFont(size=12)
        )
        self.file_label.pack(side="left", padx=10, pady=10)

        file_btn = ctk.CTkButton(
            file_btn_frame,
            text="파일 선택",
            command=self.select_file,
            width=150
        )
        file_btn.pack(side="right", padx=10, pady=10)

        # 미리보기 영역
        preview_label = ctk.CTkLabel(
            self.tab_file,
            text="파일 미리보기:",
            font=ctk.CTkFont(size=12)
        )
        preview_label.grid(row=2, column=0, padx=10, pady=(10, 5), sticky="w")

        self.file_preview = ctk.CTkTextbox(
            self.tab_file,
            font=ctk.CTkFont(size=12),
            state="disabled"
        )
        self.file_preview.grid(row=3, column=0, padx=10, pady=10, sticky="nsew")

        # 파일 경로 저장
        self.selected_file_path = None

    def create_button_frame(self):
        """버튼 프레임 생성"""
        button_frame = ctk.CTkFrame(self)
        button_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        # 검색 버튼
        self.search_btn = ctk.CTkButton(
            button_frame,
            text="검색량 조회",
            command=self.start_search,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            width=200
        )
        self.search_btn.pack(side="left", padx=10, pady=10)

        # 진행률 표시
        self.progress_label = ctk.CTkLabel(
            button_frame,
            text="",
            font=ctk.CTkFont(size=12)
        )
        self.progress_label.pack(side="left", padx=20, pady=10)

        # 내보내기 버튼
        self.export_btn = ctk.CTkButton(
            button_frame,
            text="Excel로 내보내기",
            command=self.export_to_excel,
            width=150,
            state="disabled"
        )
        self.export_btn.pack(side="right", padx=10, pady=10)

        # 초기화 버튼
        clear_btn = ctk.CTkButton(
            button_frame,
            text="초기화",
            command=self.clear_results,
            width=100
        )
        clear_btn.pack(side="right", padx=10, pady=10)

    def create_result_frame(self):
        """결과 테이블 프레임 생성"""
        result_frame = ctk.CTkFrame(self)
        result_frame.grid(row=3, column=0, padx=20, pady=(10, 20), sticky="nsew")
        result_frame.grid_columnconfigure(0, weight=1)
        result_frame.grid_rowconfigure(1, weight=1)

        self.grid_rowconfigure(3, weight=2)

        # 제목
        result_label = ctk.CTkLabel(
            result_frame,
            text="검색 결과",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        result_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        # Treeview 스타일 설정
        self.setup_treeview_style()

        # Treeview 컨테이너 프레임
        tree_container = tk.Frame(result_frame, bg='white')
        tree_container.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")

        # 스크롤바
        v_scrollbar = ttk.Scrollbar(tree_container, orient="vertical")
        h_scrollbar = ttk.Scrollbar(tree_container, orient="horizontal")

        # Treeview 위젯 생성
        self.result_tree = ttk.Treeview(
            tree_container,
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set,
            style="Custom.Treeview",
            show="headings",
            selectmode="extended"  # 여러 행 선택 가능
        )

        v_scrollbar.config(command=self.result_tree.yview)
        h_scrollbar.config(command=self.result_tree.xview)

        # 복사 기능 바인딩
        self.setup_copy_functionality()

        # 그리드 배치
        self.result_tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")

        tree_container.grid_rowconfigure(0, weight=1)
        tree_container.grid_columnconfigure(0, weight=1)

        # 결과 데이터 저장
        self.result_data = None

    def setup_treeview_style(self):
        """Treeview 스타일 설정 (엑셀 스타일)"""
        style = ttk.Style()

        # 테마 설정 - 'default' 테마가 구분선이 더 잘 보임
        try:
            style.theme_use('default')
        except:
            style.theme_use('clam')

        # Treeview 전체 스타일 - 모든 셀에 구분선
        style.configure("Custom.Treeview",
                       background="white",
                       foreground="black",
                       fieldbackground="white",
                       borderwidth=1,
                       relief="solid",
                       rowheight=32,
                       font=('Segoe UI', 10),
                       # 행 사이 구분선 추가
                       bordercolor="#DDDDDD",
                       lightcolor="#DDDDDD",
                       darkcolor="#DDDDDD")

        # Treeview 헤더 스타일 - 굵은 테두리
        style.configure("Custom.Treeview.Heading",
                       background="#E0E0E0",
                       foreground="black",
                       borderwidth=1,
                       relief="solid",
                       font=('Segoe UI', 10, 'bold'),
                       padding=[5, 5])

        # 헤더 호버 효과
        style.map("Custom.Treeview.Heading",
                 background=[('active', '#D0D0D0')],
                 relief=[('active', 'raised')])

        # 행 선택 색상 - 더 선명한 강조
        style.map("Custom.Treeview",
                 background=[('selected', 'focus', '#0078D7'),   # 포커스 시 진한 파란색
                            ('selected', '!focus', '#B3D9FF')],  # 포커스 없을 때 연한 파란색
                 foreground=[('selected', 'focus', 'white'),     # 포커스 시 흰색 글자
                            ('selected', '!focus', 'black')])    # 포커스 없을 때 검은 글자

        # 레이아웃 설정 - 셀 경계선을 위한 레이아웃
        style.layout("Custom.Treeview", [
            ('Custom.Treeview.treearea', {'sticky': 'nswe'})
        ])

        # 추가 옵션: 각 항목 사이에 구분선
        self.option_add('*TCombobox*Listbox.selectBackground', '#CCE8FF')

    def setup_copy_functionality(self):
        """복사 기능 설정"""
        # Ctrl+C로 선택된 데이터 복사
        self.result_tree.bind('<Control-c>', self.copy_selection)
        self.result_tree.bind('<Control-C>', self.copy_selection)

        # 마우스 우클릭 메뉴
        self.result_tree.bind('<Button-3>', self.show_context_menu)

        # 마우스 드래그로 여러 행 선택
        self.result_tree.bind('<ButtonPress-1>', self.on_mouse_press)
        self.result_tree.bind('<B1-Motion>', self.on_mouse_drag)
        self.result_tree.bind('<ButtonRelease-1>', self.on_mouse_release)

        # 컨텍스트 메뉴 생성
        self.context_menu = tk.Menu(self.result_tree, tearoff=0)
        self.context_menu.add_command(label="복사 (Ctrl+C)", command=lambda: self.copy_selection(None))
        self.context_menu.add_command(label="모두 선택 (Ctrl+A)", command=self.select_all)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="선택한 행 Excel로 내보내기", command=self.export_selection_to_excel)

        # Ctrl+A로 모두 선택
        self.result_tree.bind('<Control-a>', lambda e: self.select_all())
        self.result_tree.bind('<Control-A>', lambda e: self.select_all())

        # 드래그 상태 변수
        self.drag_start_item = None
        self.is_dragging = False
        self.last_selected_item = None  # Shift 클릭 범위 선택을 위한 마지막 선택 항목

    def copy_selection(self, event):
        """선택된 데이터를 클립보드에 복사 (헤더 제외)"""
        selection = self.result_tree.selection()
        if not selection:
            return

        # 선택된 행들을 표시 순서대로 정렬
        all_items = self.result_tree.get_children()
        sorted_selection = sorted(selection, key=lambda x: all_items.index(x))

        # 선택된 행들의 데이터 수집 (헤더 제외)
        copied_data = []

        # 선택된 행 데이터만 추가 (순서대로)
        for item in sorted_selection:
            values = self.result_tree.item(item)['values']
            row_data = '\t'.join(str(val) for val in values)
            copied_data.append(row_data)

        # 클립보드에 복사 (Windows용 줄바꿈 포함)
        clipboard_text = '\r\n'.join(copied_data)
        self.clipboard_clear()
        self.clipboard_append(clipboard_text)

        # Windows 클립보드 업데이트 (즉시 반영)
        self.update()

        # 사용자 피드백
        self.progress_label.configure(
            text=f"{len(selection)}개 행 복사됨 (행별로 구분됨)",
            text_color="green"
        )
        self.after(2000, lambda: self.progress_label.configure(text=""))

    def select_all(self):
        """모든 행 선택"""
        for item in self.result_tree.get_children():
            self.result_tree.selection_add(item)

    def on_mouse_press(self, event):
        """마우스 클릭 시작"""
        # 클릭한 행 확인
        item = self.result_tree.identify_row(event.y)

        if item:
            self.drag_start_item = item
            self.is_dragging = False

            # Shift 키를 누른 경우: 범위 선택
            if event.state & 0x0001:  # Shift 키 확인
                if self.last_selected_item:
                    # 범위 선택
                    all_items = self.result_tree.get_children()
                    try:
                        start_idx = all_items.index(self.last_selected_item)
                        end_idx = all_items.index(item)

                        if start_idx > end_idx:
                            start_idx, end_idx = end_idx, start_idx

                        # 기존 선택 유지하면서 범위 추가
                        for i in range(start_idx, end_idx + 1):
                            self.result_tree.selection_add(all_items[i])
                    except ValueError:
                        pass
            # Ctrl 키를 누른 경우: 다중 선택 (토글)
            elif event.state & 0x0004:  # Ctrl 키 확인
                if item in self.result_tree.selection():
                    self.result_tree.selection_remove(item)
                else:
                    self.result_tree.selection_add(item)
                    self.last_selected_item = item
            # 일반 클릭: 단일 선택
            else:
                self.result_tree.selection_remove(self.result_tree.selection())
                self.result_tree.selection_add(item)
                self.last_selected_item = item
        else:
            # 빈 공간 클릭 시 모든 선택 해제
            self.result_tree.selection_remove(self.result_tree.selection())
            self.drag_start_item = None
            self.last_selected_item = None

    def on_mouse_drag(self, event):
        """마우스 드래그 중"""
        self.is_dragging = True

        # 현재 마우스 위치의 행
        current_item = self.result_tree.identify_row(event.y)

        if current_item and self.drag_start_item:
            # 모든 행 가져오기
            all_items = self.result_tree.get_children()

            try:
                # 시작과 끝 인덱스 찾기
                start_idx = all_items.index(self.drag_start_item)
                end_idx = all_items.index(current_item)

                # 범위 정렬
                if start_idx > end_idx:
                    start_idx, end_idx = end_idx, start_idx

                # 기존 선택 해제 (Ctrl 키를 누르지 않은 경우)
                if not (event.state & 0x0004):
                    self.result_tree.selection_remove(self.result_tree.selection())

                # 범위 내 모든 행 선택
                for i in range(start_idx, end_idx + 1):
                    self.result_tree.selection_add(all_items[i])

            except ValueError:
                pass

    def on_mouse_release(self, event):
        """마우스 클릭 해제"""
        # 드래그가 완료된 경우 마지막 선택 항목 업데이트
        if self.is_dragging and self.drag_start_item:
            item = self.result_tree.identify_row(event.y)
            if item:
                self.last_selected_item = item

        self.drag_start_item = None
        self.is_dragging = False

    def show_context_menu(self, event):
        """우클릭 컨텍스트 메뉴 표시"""
        # 클릭한 위치의 아이템 선택
        item = self.result_tree.identify_row(event.y)
        if item:
            # 이미 선택된 항목이 아니면 선택
            if item not in self.result_tree.selection():
                self.result_tree.selection_set(item)

            # 메뉴 표시
            self.context_menu.post(event.x_root, event.y_root)

    def export_selection_to_excel(self):
        """선택된 행만 Excel로 내보내기"""
        selection = self.result_tree.selection()
        if not selection:
            messagebox.showwarning("경고", "선택된 데이터가 없습니다.")
            return

        # 선택된 행의 인덱스 가져오기
        selected_indices = []
        all_items = self.result_tree.get_children()
        for item in selection:
            idx = all_items.index(item)
            selected_indices.append(idx)

        # 선택된 행만 필터링
        if self.result_data is not None:
            selected_df = self.result_data.iloc[selected_indices].copy()

            # 저장 경로 선택
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            default_filename = f"keyword_search_selection_{timestamp}.xlsx"

            file_path = filedialog.asksaveasfilename(
                title="선택 항목 저장",
                defaultextension=".xlsx",
                initialfile=default_filename,
                filetypes=[("Excel files", "*.xlsx")]
            )

            if file_path:
                try:
                    selected_df.to_excel(file_path, index=False, engine='openpyxl')
                    messagebox.showinfo("성공", f"선택된 {len(selected_indices)}개 항목이 저장되었습니다:\n{file_path}")
                except Exception as e:
                    messagebox.showerror("오류", f"저장 실패: {str(e)}")

    def select_file(self):
        """파일 선택"""
        file_path = filedialog.askopenfilename(
            title="키워드 파일 선택",
            filetypes=[
                ("Excel files", "*.xlsx"),
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )

        if file_path:
            self.selected_file_path = file_path
            filename = os.path.basename(file_path)
            self.file_label.configure(text=f"선택된 파일: {filename}")

            # 미리보기 로드
            self.load_file_preview(file_path)

    def load_file_preview(self, file_path: str):
        """파일 미리보기 로드"""
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)

            # 첫 10행 미리보기
            preview = df.head(10).to_string(index=False)

            self.file_preview.configure(state="normal")
            self.file_preview.delete("1.0", "end")
            self.file_preview.insert("1.0", preview)
            self.file_preview.configure(state="disabled")

        except Exception as e:
            messagebox.showerror("오류", f"파일 로드 실패: {str(e)}")

    def get_keywords(self) -> List[str]:
        """입력된 키워드 가져오기"""
        active_tab = self.tabview.get()

        if active_tab == "텍스트 입력":
            text = self.text_input.get("1.0", "end-1c")
            keywords = [kw.strip() for kw in text.split('\n') if kw.strip()]
            return keywords

        elif active_tab == "파일 업로드":
            if not self.selected_file_path:
                messagebox.showwarning("경고", "파일을 선택해주세요.")
                return []

            try:
                if self.selected_file_path.endswith('.csv'):
                    df = pd.read_csv(self.selected_file_path)
                else:
                    df = pd.read_excel(self.selected_file_path)

                # 첫 번째 열을 키워드로 사용
                keywords = df.iloc[:, 0].astype(str).tolist()
                keywords = [kw.strip() for kw in keywords if kw.strip() and kw != 'nan']
                return keywords

            except Exception as e:
                messagebox.showerror("오류", f"파일 읽기 실패: {str(e)}")
                return []

        return []

    def start_search(self):
        """검색 시작 (비동기)"""
        if not self.api:
            messagebox.showerror("오류", "API가 연결되지 않았습니다. API 설정을 확인해주세요.")
            return

        keywords = self.get_keywords()

        if not keywords:
            messagebox.showwarning("경고", "키워드를 입력해주세요.")
            return

        # 버튼 비활성화
        self.search_btn.configure(state="disabled")
        self.progress_label.configure(text=f"검색 중... (총 {len(keywords)}개 키워드)")

        # 별도 스레드에서 검색 수행
        thread = threading.Thread(target=self.perform_search, args=(keywords,))
        thread.daemon = True
        thread.start()

    def perform_search(self, keywords: List[str]):
        """실제 검색 수행"""
        try:
            results = self.api.get_keyword_search_volume(keywords)

            # UI 업데이트는 메인 스레드에서
            self.after(0, lambda: self.display_results(results, keywords))

        except Exception as e:
            self.after(0, lambda: messagebox.showerror("오류", f"검색 실패: {str(e)}"))
            self.after(0, lambda: self.search_btn.configure(state="normal"))
            self.after(0, lambda: self.progress_label.configure(text=""))

    def display_results(self, results: List[Dict], original_keywords: List[str]):
        """검색 결과 표시"""
        if not results:
            messagebox.showinfo("정보", "검색 결과가 없습니다.")
            self.search_btn.configure(state="normal")
            self.progress_label.configure(text="")
            return

        # DataFrame으로 변환
        df = pd.DataFrame(results)

        # 열 이름 한글화
        column_mapping = {
            "relKeyword": "키워드",
            "monthlyPcQcCnt": "PC 검색수",
            "monthlyMobileQcCnt": "모바일 검색수",
            "monthlyAvePcClkCnt": "PC 클릭수",
            "monthlyAveMobileClkCnt": "모바일 클릭수",
            "monthlyAvePcCtr": "PC CTR",
            "monthlyAveMobileCtr": "모바일 CTR",
            "plAvgDepth": "경쟁도",
            "compIdx": "경쟁도 지수"
        }

        df.rename(columns=column_mapping, inplace=True)

        # 중복 키워드 제거 (첫 번째 것만 유지)
        df = df.drop_duplicates(subset=['키워드'], keep='first')

        # 총 검색량 계산 (PC + 모바일)
        if "PC 검색수" in df.columns and "모바일 검색수" in df.columns:
            try:
                # 숫자로 변환 가능한 것만 계산
                df["총 검색량"] = pd.to_numeric(df["PC 검색수"], errors='coerce').fillna(0) + \
                                 pd.to_numeric(df["모바일 검색수"], errors='coerce').fillna(0)
                df["총 검색량"] = df["총 검색량"].astype(int)
            except:
                df["총 검색량"] = "계산 불가"

        # 입력한 키워드 순서대로 정렬
        # 먼저 키워드와 인덱스 매핑 생성
        keyword_order = {kw: idx for idx, kw in enumerate(original_keywords)}

        # 각 행에 순서 인덱스 추가
        df["_order"] = df["키워드"].map(lambda x: keyword_order.get(x, 999999))

        # 순서대로 정렬
        df = df.sort_values("_order")

        # 임시 순서 열 제거
        df = df.drop(columns=["_order"])

        # 열 순서 재정렬 (키워드, PC검색수, 모바일검색수, 총검색량, 나머지...)
        cols = df.columns.tolist()
        desired_order = ["키워드", "PC 검색수", "모바일 검색수", "총 검색량"]
        other_cols = [c for c in cols if c not in desired_order]
        final_cols = [c for c in desired_order if c in cols] + other_cols
        df = df[final_cols]

        # 결과 저장
        self.result_data = df

        # Treeview에 데이터 표시
        self.populate_treeview(df)

        # 버튼 상태 업데이트
        self.search_btn.configure(state="normal")
        self.export_btn.configure(state="normal")
        self.progress_label.configure(
            text=f"완료! ({len(results)}개 키워드 조회됨)",
            text_color="green"
        )

    def populate_treeview(self, df: pd.DataFrame):
        """DataFrame 데이터를 Treeview에 표시"""
        # 기존 데이터 삭제
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)

        # 교차 행 색상 태그 설정 (더 선명한 구분)
        # 각 행에 하단 테두리를 추가하여 구분선 효과
        self.result_tree.tag_configure('oddrow',
                                      background='#FFFFFF',
                                      font=('Segoe UI', 10))
        self.result_tree.tag_configure('evenrow',
                                      background='#F9F9F9',
                                      font=('Segoe UI', 10))

        # 열 설정
        columns = list(df.columns)
        self.result_tree['columns'] = columns

        # 열 너비 및 정렬 설정
        for idx, col in enumerate(columns):
            # 헤더 설정
            self.result_tree.heading(col, text=col, anchor='center')

            # 열 너비 계산 (한글 고려)
            max_width = self.calculate_column_width(df, col)

            # 숫자 열은 우측 정렬, 텍스트는 좌측 정렬
            if col == "키워드":
                anchor = 'w'
                width = max(max_width, 150)
            else:
                anchor = 'e'
                width = max(max_width, 100)

            # 각 열에 구분선 스타일 적용
            self.result_tree.column(col,
                                   width=width,
                                   anchor=anchor,
                                   minwidth=80,
                                   stretch=True)

        # 데이터 삽입 (교차 행 색상)
        for idx, row in df.iterrows():
            values = [str(val) for val in row]
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            self.result_tree.insert('', 'end', values=values, tags=(tag,))

        # 구분선 그리기
        self.draw_grid_lines()

    def calculate_column_width(self, df: pd.DataFrame, col: str) -> int:
        """열의 적절한 너비 계산 (한글 고려)"""
        def get_display_width(text):
            """텍스트의 실제 표시 너비 계산"""
            width = 0
            for char in str(text):
                if ord(char) > 127:
                    width += 2
                else:
                    width += 1
            return width

        # 헤더 너비
        header_width = get_display_width(col)

        # 데이터 최대 너비
        if len(df) > 0:
            max_data_width = df[col].astype(str).apply(get_display_width).max()
        else:
            max_data_width = 0

        # 픽셀로 변환 (대략적인 계산: 1글자 = 8픽셀)
        max_width = max(header_width, max_data_width)
        return max_width * 8 + 20  # 패딩 추가

    def draw_grid_lines(self):
        """Treeview에 그리드 라인(구분선) 그리기"""
        # Treeview의 스타일을 업데이트하여 구분선을 더욱 선명하게

        # 각 행마다 하단에 구분선을 추가하는 태그 업데이트
        self.result_tree.tag_configure('oddrow',
                                      background='#FFFFFF',
                                      font=('Segoe UI', 10))
        self.result_tree.tag_configure('evenrow',
                                      background='#F5F5F5',
                                      font=('Segoe UI', 10))

        # Treeview를 다시 그려서 구분선 표시
        self.result_tree.update_idletasks()

    def export_to_excel(self):
        """Excel로 내보내기"""
        if self.result_data is None:
            messagebox.showwarning("경고", "내보낼 데이터가 없습니다.")
            return

        # 저장 경로 선택
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_filename = f"keyword_search_result_{timestamp}.xlsx"

        file_path = filedialog.asksaveasfilename(
            title="결과 저장",
            defaultextension=".xlsx",
            initialfile=default_filename,
            filetypes=[("Excel files", "*.xlsx")]
        )

        if file_path:
            try:
                self.result_data.to_excel(file_path, index=False, engine='openpyxl')
                messagebox.showinfo("성공", f"결과가 저장되었습니다:\n{file_path}")
            except Exception as e:
                messagebox.showerror("오류", f"저장 실패: {str(e)}")

    def clear_results(self):
        """결과 초기화"""
        # Treeview 데이터 삭제
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)

        self.result_data = None
        self.export_btn.configure(state="disabled")
        self.progress_label.configure(text="")

    def open_config_dialog(self):
        """API 설정 다이얼로그"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("네이버 API 설정")
        dialog.geometry("500x400")
        dialog.transient(self)
        dialog.grab_set()

        # 현재 설정 로드
        current_config = {"client_id": "", "client_secret": "", "customer_id": ""}
        if os.path.exists("config.json"):
            try:
                with open("config.json", 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    current_config = config.get("naver_api", current_config)
            except:
                pass

        # 입력 필드
        fields = {}

        ctk.CTkLabel(
            dialog,
            text="네이버 검색광고 API 설정",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=20)

        for key, label in [
            ("client_id", "Client ID"),
            ("client_secret", "Client Secret"),
            ("customer_id", "Customer ID")
        ]:
            frame = ctk.CTkFrame(dialog)
            frame.pack(padx=20, pady=10, fill="x")

            ctk.CTkLabel(frame, text=label, width=120).pack(side="left", padx=10)

            entry = ctk.CTkEntry(frame, width=300)
            entry.pack(side="right", padx=10)
            entry.insert(0, current_config.get(key, ""))

            fields[key] = entry

        def save_config():
            config = {
                "naver_api": {
                    "client_id": fields["client_id"].get(),
                    "client_secret": fields["client_secret"].get(),
                    "customer_id": fields["customer_id"].get()
                }
            }

            try:
                with open("config.json", 'w', encoding='utf-8') as f:
                    json.dump(config, f, indent=2, ensure_ascii=False)

                self.load_api_config()
                self.update_status()
                messagebox.showinfo("성공", "설정이 저장되었습니다.")
                dialog.destroy()

            except Exception as e:
                messagebox.showerror("오류", f"설정 저장 실패: {str(e)}")

        # 저장 버튼
        ctk.CTkButton(
            dialog,
            text="저장",
            command=save_config,
            width=200,
            height=40
        ).pack(pady=20)

        # 도움말
        help_text = "네이버 검색광고 관리 시스템에서\nAPI 키를 발급받아 입력해주세요."
        ctk.CTkLabel(
            dialog,
            text=help_text,
            font=ctk.CTkFont(size=11),
            text_color="gray"
        ).pack(pady=10)

    def update_status(self):
        """상태 업데이트"""
        if self.api:
            self.status_label.configure(text="상태: API 연결됨", text_color="green")
        else:
            self.status_label.configure(text="상태: API 미연결", text_color="red")


def main():
    """메인 함수"""
    app = KeywordSearchApp()
    app.mainloop()


if __name__ == "__main__":
    main()
