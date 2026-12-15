from collections import Counter
import re
from PyPDF2 import PdfReader
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "document_text" not in st.session_state:
  st.session_state.document_text = ""

if "page_texts" not in st.session_state:
  st.session_state.page_texts = []

if "file_name" not in st.session_state:
  st.session_state.file_name = ""

if "summary" not in st.session_state:
  st.session_state.summary = ""

if "theme_mode" not in st.session_state:
  st.session_state.theme_mode = "Light"


# --------------------------------------------------
# THEME PALETTE
# --------------------------------------------------


def get_palette(mode: str) -> dict:
  if mode == "Dark":
    return {
        "app_bg": "#110f1f",
        "sidebar_bg": "#171429",
        "sidebar_border": "#2b2647",
        "brand_bg": "linear-gradient(135deg, #252044, #1b1733)",
        "heading": "#f4f2ff",
        "subtitle": "#a6a0c4",
        "card_bg": "#1b1830",
        "card_border": "#2c274a",
        "card_title": "#ffffff",
        "card_text": "#c4bfe0",
        "pill_bg": "#1e1a36",
        "pill_border": "#2e294d",
        "pill_hover_bg": "#29234a",
        "pill_hover_border": "#9578f5",
        "tag_color": "#b79eff",
        "hr_color": "#2b2647",
        "input_bg": "#171429",
        "input_text": "#f4f2ff",
    }
  return {
      "app_bg": "#f6f5ff",
      "sidebar_bg": "#ffffff",
      "sidebar_border": "#e9e5fa",
      "brand_bg": "linear-gradient(135deg, #eeeaff, #f7f4ff)",
      "heading": "#29245c",
      "subtitle": "#77748f",
      "card_bg": "#ffffff",
      "card_border": "#e9e5f5",
      "card_title": "#17152a",
      "card_text": "#625f73",
      "pill_bg": "#faf9ff",
      "pill_border": "#e6e0fa",
      "pill_hover_bg": "#eeeaff",
      "pill_hover_border": "#a995ee",
      "tag_color": "#7657d8",
      "hr_color": "#e6e1f2",
      "input_bg": "#ffffff",
      "input_text": "#29245c",
  }


palette = get_palette(st.session_state.theme_mode)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    f"""
<style>

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {{
    background-color: {palette["app_bg"]} !important;
    color: {palette["heading"]} !important;
}}

.block-container {{
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

header {{
    background: transparent !important;
}}

/* Main heading */

.main-heading {{
    color: {palette["heading"]} !important;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}}

.main-subtitle {{
    color: {palette["subtitle"]} !important;
    font-size: 16px;
    margin-bottom: 28px;
}}

/* Sidebar */

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {{
    background: {palette["sidebar_bg"]} !important;
    border-right: 1px solid {palette["sidebar_border"]} !important;
    color: {palette["heading"]} !important;
}}

.sidebar-brand {{
    background: {palette["brand_bg"]} !important;
    padding: 20px;
    border-radius: 16px;
    margin-bottom: 25px;
    border: 1px solid {palette["card_border"]};
}}

.sidebar-brand h2 {{
    color: {palette["heading"]} !important;
    font-size: 23px;
    margin: 0;
}}

.sidebar-brand p {{
    color: {palette["subtitle"]} !important;
    font-size: 13px;
    margin: 8px 0 0 0;
}}

.sidebar-heading {{
    color: {palette["heading"]} !important;
    font-size: 16px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 10px;
}}

/* Navigation buttons - clean full-width pills with visible text */

section[data-testid="stSidebar"] div[data-testid="stRadio"] > div[role="radiogroup"] {{
    gap: 8px !important;
    width: 100% !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] > div[role="radiogroup"] > label {{
    background: {palette["pill_bg"]} !important;
    border: 1px solid {palette["pill_border"]} !important;
    border-radius: 12px !important;
    padding: 11px 16px !important;
    margin: 0 !important;
    width: 100% !important;
    box-sizing: border-box !important;
    cursor: pointer !important;
    transition: all 0.15s ease !important;
    display: flex !important;
    align-items: center !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] input[type="radio"] {{
    position: absolute !important;
    opacity: 0 !important;
    pointer-events: none !important;
    width: 0 !important;
    height: 0 !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] [data-testid="stMarkdownContainer"],
section[data-testid="stSidebar"] div[data-testid="stRadio"] [data-testid="stMarkdownContainer"] p {{
    display: block !important;
    color: {palette["heading"]} !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    margin: 0 !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] > div[role="radiogroup"] > label:hover {{
    background: {palette["pill_hover_bg"]} !important;
    border-color: {palette["pill_hover_border"]} !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input[type="radio"]:checked) {{
    background: linear-gradient(90deg, #7657e8, #9b78f2) !important;
    border-color: #7657e8 !important;
    box-shadow: 0 4px 12px rgba(118, 87, 232, 0.28) !important;
}}

section[data-testid="stSidebar"] div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input[type="radio"]:checked) [data-testid="stMarkdownContainer"],
section[data-testid="stSidebar"] div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input[type="radio"]:checked) [data-testid="stMarkdownContainer"] p {{
    color: #ffffff !important;
}}

/* Feature cards */

.feature-card {{
    background: {palette["card_bg"]} !important;
    border: 1px solid {palette["card_border"]} !important;
    border-radius: 17px;
    padding: 23px;
    min-height: 190px;
    box-shadow: 0 4px 15px rgba(10, 8, 25, 0.14);
}}

.feature-card h3 {{
    color: {palette["card_title"]} !important;
    font-size: 19px;
    font-weight: 750;
    margin-bottom: 18px;
}}

.feature-card p {{
    color: {palette["card_text"]} !important;
    font-size: 14px;
    line-height: 1.7;
}}

.feature-tag {{
    color: {palette["tag_color"]} !important;
    font-size: 13px;
    font-weight: 700;
    margin-top: 15px;
}}

/* Content cards */

.content-card {{
    background: {palette["card_bg"]} !important;
    border: 1px solid {palette["card_border"]} !important;
    border-radius: 16px;
    padding: 23px;
    margin-bottom: 18px;
}}

.content-card h3 {{
    color: {palette["heading"]} !important;
}}

.content-card p {{
    color: {palette["subtitle"]} !important;
}}

/* Section headings */

.section-heading {{
    color: {palette["heading"]} !important;
    font-size: 25px;
    font-weight: 750;
    margin-top: 20px;
    margin-bottom: 8px;
}}

/* Upload area */

div[data-testid="stFileUploader"] > section {{
    background: {palette["card_bg"]} !important;
    padding: 20px;
    border: 2px dashed #a995ee !important;
    border-radius: 16px;
    color: {palette["heading"]} !important;
}}

/* Buttons */

.stButton button,
.stDownloadButton button {{
    background: linear-gradient(90deg, #7657e8, #a17af5) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px;
    font-weight: 650;
    padding: 10px 20px;
}}

.stButton button:hover,
.stDownloadButton button:hover {{
    background: #6243c8 !important;
    color: #ffffff !important;
    border: none !important;
}}

/* Metrics */

div[data-testid="stMetric"] {{
    background: {palette["card_bg"]} !important;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid {palette["card_border"]} !important;
}}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
    color: {palette["heading"]} !important;
}}

/* Text input */

.stTextInput input {{
    background-color: {palette["input_bg"]} !important;
    color: {palette["input_text"]} !important;
    border-color: {palette["card_border"]} !important;
    border-radius: 10px;
}}

/* Expanders */

div[data-testid="stExpander"] {{
    background-color: {palette["card_bg"]} !important;
    border: 1px solid {palette["card_border"]} !important;
    border-radius: 12px !important;
}}

/* Divider */

hr {{
    border-color: {palette["hr_color"]} !important;
}}

</style>
""",
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------


def reset_app():
  st.cache_data.clear()
  st.cache_resource.clear()

  for key in ["document_text", "page_texts", "file_name", "summary"]:
    st.session_state.pop(key, None)


def split_sentences(text: str) -> list[str]:
  cleaned = re.sub(r"\s+", " ", text or "").strip()
  if not cleaned:
    return []
  raw_sentences = re.split(r"(?<!\bDr)(?<!\bMr)(?<!\bMs)(?<!\be\.g)(?<!\bi\.e)[.!?]+\s+", cleaned)
  return [s.strip() for s in raw_sentences if len(s.split()) > 5]


def extract_pdf(uploaded_file):
  reader = PdfReader(uploaded_file)

  all_text = ""
  pages = []

  for number, page in enumerate(reader.pages, start=1):
    page_text = page.extract_text() or ""

    pages.append({"page": number, "text": page_text})

    all_text += page_text + "\n"

  return all_text, pages, len(reader.pages)


def generate_summary(text: str, num_sentences: int = 5) -> str:
  sentences = split_sentences(text)

  if not sentences:
    return "Not enough text to generate a summary."

  stop_words = {
      "the",
      "and",
      "for",
      "are",
      "with",
      "this",
      "that",
      "from",
      "was",
      "were",
      "have",
      "has",
      "you",
      "your",
      "will",
      "can",
      "not",
      "but",
      "its",
      "they",
      "their",
      "been",
      "into",
      "also",
      "which",
      "when",
      "where",
      "there",
  }

  words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
  frequency = Counter(word for word in words if word not in stop_words)

  scored_sentences = []
  for idx, sentence in enumerate(sentences):
    sentence_words = re.findall(r"\b[a-zA-Z]{3,}\b", sentence.lower())
    if not sentence_words:
      continue
    score = sum(frequency.get(word, 0) for word in sentence_words) / len(sentence_words)
    scored_sentences.append((score, idx, sentence))

  top_items = sorted(
      scored_sentences, key=lambda item: item[0], reverse=True
  )[: max(1, min(num_sentences, len(scored_sentences)))]

  ordered = sorted(top_items, key=lambda item: item[1])
  return " ".join(sentence for _, _, sentence in ordered)


def find_answers(question: str, pages: list[dict], top_k: int = 5):
  question_words = set(re.findall(r"\b[a-zA-Z]{3,}\b", question.lower()))

  stop_words = {
      "the",
      "and",
      "for",
      "are",
      "with",
      "what",
      "when",
      "where",
      "which",
      "this",
      "that",
      "does",
      "from",
      "about",
      "can",
      "you",
      "how",
      "who",
      "why",
  }

  question_words -= stop_words
  if not question_words:
    question_words = set(re.findall(r"\b[a-zA-Z]{2,}\b", question.lower()))

  matches = []

  for page in pages:
    sentences = split_sentences(page["text"])
    if not sentences and page["text"].strip():
      sentences = [s.strip() for s in re.split(r"[.!?]+", page["text"]) if s.strip()]

    for sentence in sentences:
      sentence_words = set(re.findall(r"\b[a-zA-Z]{2,}\b", sentence.lower()))
      overlap = len(question_words & sentence_words)
      if overlap > 0:
        matches.append((overlap, sentence, page["page"]))

  matches.sort(key=lambda item: item[0], reverse=True)
  return matches[:top_k]


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
  st.markdown(
      """
    <div class="sidebar-brand">
        <h2>📚 DocuMind AI</h2>
        <p>Intelligent Document Assistant</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

  st.markdown(
      '<div class="sidebar-heading">NAVIGATION</div>', unsafe_allow_html=True
  )

  selected_page = st.radio(
      "Choose a section",
      [
          "🏠 Dashboard",
          "📄 Document Analysis",
          "🧠 Quick Summary",
          "💬 Ask Documents",
      ],
      label_visibility="collapsed",
  )

  st.divider()

  st.markdown(
      '<div class="sidebar-heading">🌗 APPEARANCE</div>',
      unsafe_allow_html=True,
  )

  if hasattr(st, "segmented_control"):
    chosen_mode = st.segmented_control(
        "Theme",
        options=["Light", "Dark"],
        default=st.session_state.theme_mode,
        label_visibility="collapsed",
    )
  else:
    chosen_mode = st.selectbox(
        "Theme",
        options=["Light", "Dark"],
        index=0 if st.session_state.theme_mode == "Light" else 1,
        label_visibility="collapsed",
    )

  if chosen_mode and chosen_mode != st.session_state.theme_mode:
    st.session_state.theme_mode = chosen_mode
    st.rerun()

  st.divider()

  st.markdown(
      '<div class="sidebar-heading">📁 DOCUMENT STATUS</div>',
      unsafe_allow_html=True,
  )

  if st.session_state.file_name:
    st.success("Document uploaded")
    st.caption(f"📄 {st.session_state.file_name}")

    if st.button("🔄 Reset & Rerun", use_container_width=True):
      reset_app()
      st.rerun()

  else:
    st.info("No document uploaded yet.")
    st.caption("Upload a PDF from your Dashboard to get started.")

  st.divider()

  st.caption("✨ Your documents, understood smarter.")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if selected_page == "🏠 Dashboard":
  st.markdown(
      '<div class="main-heading">Welcome to DocuMind AI ✨</div>',
      unsafe_allow_html=True,
  )

  st.markdown(
      '<div class="main-subtitle">'
      "Upload your documents, understand them, and find answers faster."
      "</div>",
      unsafe_allow_html=True,
  )

  col1, col2, col3 = st.columns(3)

  with col1:
    st.markdown(
        """
        <div class="feature-card">
            <h3>📄 Smart Reading</h3>
            <p>Extract and read text from your PDF documents easily.</p>
            <div class="feature-tag">DOCUMENT EXTRACTION</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

  with col2:
    st.markdown(
        """
        <div class="feature-card">
            <h3>🧠 Quick Summary</h3>
            <p>Understand important points without reading every page.</p>
            <div class="feature-tag">AUTOMATIC SUMMARY</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

  with col3:
    st.markdown(
        """
        <div class="feature-card">
            <h3>💬 Ask Questions</h3>
            <p>Ask questions and find relevant information in your PDF.</p>
            <div class="feature-tag">DOCUMENT QUESTION ANSWERING</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

  st.write("")
  st.divider()

  st.markdown(
      '<div class="section-heading">📤 Upload Your Document</div>',
      unsafe_allow_html=True,
  )

  st.caption("Choose a PDF file to begin your document analysis.")

  uploaded_file = st.file_uploader(
      "Upload PDF", type=["pdf"], key="dashboard_uploader"
  )

  if uploaded_file is not None:
    try:
      text, pages, total_pages = extract_pdf(uploaded_file)

      if not text.strip():
        st.warning("No selectable text found. This may be a scanned PDF.")
      else:
        st.session_state.document_text = text
        st.session_state.page_texts = pages
        st.session_state.file_name = uploaded_file.name
        st.session_state.summary = ""
        st.success(f"Successfully uploaded: {uploaded_file.name}")
        st.rerun()

    except Exception as error:
      st.error(f"Could not read this PDF: {error}")

  st.write("")

  st.markdown(
      '<div class="section-heading">📊 Your Workspace</div>',
      unsafe_allow_html=True,
  )

  if st.session_state.document_text:
    col1, col2, col3 = st.columns(3)

    with col1:
      st.metric("Document Pages", len(st.session_state.page_texts))

    with col2:
      st.metric("Total Words", len(st.session_state.document_text.split()))

    with col3:
      st.metric("Document Status", "Ready")

    st.info(
        "Your document is ready. Use the navigation menu "
        "to analyse, summarise, or ask questions."
    )

  else:
    st.markdown(
        """
        <div class="content-card">
            <h3>Your document workspace is ready!</h3>
            <p>
                Upload a PDF to unlock document reading,
                automatic summaries and question answering.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --------------------------------------------------
# DOCUMENT ANALYSIS
# --------------------------------------------------

elif selected_page == "📄 Document Analysis":
  st.markdown(
      '<div class="main-heading">📄 Document Analysis</div>',
      unsafe_allow_html=True,
  )

  st.markdown(
      '<div class="main-subtitle">'
      "Explore the text and details extracted from your PDF."
      "</div>",
      unsafe_allow_html=True,
  )

  if st.session_state.document_text:
    col1, col2, col3 = st.columns(3)

    with col1:
      st.metric("Total Pages", len(st.session_state.page_texts))

    with col2:
      st.metric("Total Words", len(st.session_state.document_text.split()))

    with col3:
      st.metric("Status", "Analysed")

    st.markdown(f"### 📁 {st.session_state.file_name}")
    st.markdown("### 📖 Extracted Document Text")

    for page in st.session_state.page_texts:
      with st.expander(f"Page {page['page']}"):
        st.write(
            page["text"]
            if page["text"].strip()
            else "No selectable text on this page."
        )

  else:
    st.warning(
        "No document found. Please upload a PDF from the Dashboard first."
    )


# --------------------------------------------------
# QUICK SUMMARY
# --------------------------------------------------

elif selected_page == "🧠 Quick Summary":
  st.markdown(
      '<div class="main-heading">🧠 Quick Summary</div>', unsafe_allow_html=True
  )

  st.markdown(
      '<div class="main-subtitle">'
      "Understand the important points in your document quickly."
      "</div>",
      unsafe_allow_html=True,
  )

  if st.session_state.document_text:
    st.markdown(f"**Current document:** {st.session_state.file_name}")

    num_sentences = st.slider(
        "Summary length (sentences)",
        min_value=2,
        max_value=10,
        value=5,
        step=1,
    )

    if st.button("✨ Generate Summary"):
      with st.spinner("Generating your summary..."):
        st.session_state.summary = generate_summary(
            st.session_state.document_text,
            num_sentences=num_sentences,
        )

    if st.session_state.summary:
      st.success("Your summary is ready!")

      st.markdown(
          """
            <div class="content-card">
                <h3>📌 Document Summary</h3>
            </div>
            """,
          unsafe_allow_html=True,
      )

      st.write(st.session_state.summary)

      st.download_button(
          "⬇️ Download Summary",
          data=st.session_state.summary,
          file_name="DocuMind_Summary.txt",
          mime="text/plain",
      )

  else:
    st.warning(
        "Please upload a PDF from the Dashboard before generating a summary."
    )


# --------------------------------------------------
# ASK DOCUMENTS
# --------------------------------------------------

elif selected_page == "💬 Ask Documents":
  st.markdown(
      '<div class="main-heading">💬 Ask Your Document</div>',
      unsafe_allow_html=True,
  )

  st.markdown(
      '<div class="main-subtitle">'
      "Ask a question and find relevant information in your PDF."
      "</div>",
      unsafe_allow_html=True,
  )

  if st.session_state.document_text:
    st.markdown(f"**Current document:** {st.session_state.file_name}")

    question = st.text_input(
        "What would you like to know?",
        placeholder="Example: What is this document about?",
    )

    if st.button("🔍 Find Answer"):
      if question.strip():
        answers = find_answers(question, st.session_state.page_texts)

        if answers:
          st.success("Relevant information found!")

          for score, answer, page_number in answers:
            st.markdown(
                f"""
                            <div class="content-card">
                                <p style="color:{palette["heading"]};">
                                    📌 {answer}
                                </p>
                                <p style="color:{palette["tag_color"]}; font-size:13px;">
                                    Source: Page {page_number}
                                </p>
                            </div>
                            """,
                unsafe_allow_html=True,
            )

        else:
          st.warning(
              "No matching information was found. Try using different keywords."
          )

      else:
        st.warning("Please enter a question.")

  else:
    st.warning(
        "Please upload a PDF from the Dashboard before asking questions."
    )