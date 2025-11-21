import streamlit as st
st.set_page_config(page_title="Family Spendable Amount", layout="centered")
if "step" not in st.session_state:
    st.session_state.step = 1
if "members" not in st.session_state:
    st.session_state.members = []
if "emi" not in st.session_state:
    st.session_state.emi = 0
if "savings" not in st.session_state:
    st.session_state.savings = 0
if "result" not in st.session_state:
    st.session_state.result = None
def parse_money(text):
    if text is None:
        return None
    text = str(text).strip().replace(",", "")
    if text == "":
        return None
    try:
        return int(text)
    except Exception:
        return None
def add_member(name, salary_text):
    salary = parse_money(salary_text)
    if not name or name.strip() == "":
        st.error("Enter a name.")
        return
    if salary is None:
        st.error("Enter a valid salary (numbers only). Example: 20000")
        return
    st.session_state.members.append({"name": name.strip(), "salary": salary})
    st.session_state.member_name = ""
    st.session_state.member_salary = ""
    st.success(f"Added {name.strip()} with salary ₹{salary}")
def proceed_to_emi():
    if len(st.session_state.members) == 0:
        st.error("Add at least one family member before proceeding.")
        return
    st.session_state.step = 2
def calculate_remaining(emi_text, savings_text):
    emi = parse_money(emi_text)
    sav = parse_money(savings_text)
    if emi is None:
        st.error("Enter a valid EMI amount (numbers only).")
        return
    if sav is None:
        st.error("Enter a valid savings amount (numbers only).")
        return
    total_salary = sum(m["salary"] for m in st.session_state.members)
    remaining = total_salary - emi - sav
    st.session_state.emi = emi
    st.session_state.savings = sav
    st.session_state.result = {"total_salary": total_salary,"total_emi": emi,"savings": sav,"remaining": remaining,}
    st.session_state.step = 3
def restart_all():
    st.session_state.step = 1
    st.session_state.members = []
    st.session_state.emi = 0
    st.session_state.savings = 0
    st.session_state.result = None
    for k in ("member_name", "member_salary", "emi_input", "savings_input"):
        if k in st.session_state:
            st.session_state[k] = ""
st.title("Family Spendable Amount")
col1, col2 = st.columns([1, 2])
with col1:
    if st.session_state.step == 1:
        st.subheader("Add family member")
        with st.form("member_form", clear_on_submit=True):
            name = st.text_input("Name", key="member_name")
            salary_text = st.text_input("Monthly salary (₹) — numbers only (e.g. 20000)", key="member_salary")
            submitted = st.form_submit_button("Add member")
            if submitted:
                add_member(name, salary_text)
        st.write("---")
        st.subheader("Members added")
        if st.session_state.members:
            for i, m in enumerate(st.session_state.members, start=1):
                st.write(f"{i}. {m['name']} — ₹{m['salary']}")
            st.write("")
            st.button("Proceed to EMI & Savings", on_click=proceed_to_emi, key="proceed_button")
        else:
            st.info("No members yet. Add at least one member.")
    elif st.session_state.step == 2:
        st.subheader("Enter EMI & Savings (family totals)")
        with st.form("emi_savings_form"):
            emi_text = st.text_input("Total monthly EMI (₹) — numbers only (e.g. 10000)", key="emi_input")
            savings_text = st.text_input("Family savings target (monthly) (₹) — numbers only (e.g. 5000)", key="savings_input")
            calc = st.form_submit_button("Calculate remaining")
            if calc:
                calculate_remaining(emi_text, savings_text)
    elif st.session_state.step == 3:
        st.subheader("Result ready")
        if st.session_state.result:
            r = st.session_state.result
            st.metric("Total salary (monthly)", f"₹{r['total_salary']}")
            st.metric("Total EMI (monthly)", f"₹{r['total_emi']}")
            st.metric("Family savings (monthly)", f"₹{r['savings']}")
            st.write("---")
            st.markdown(f"### Remaining amount family can spend (monthly): ₹{r['remaining']}")
        if st.button("Start over (clear all)"):
            restart_all()
with col2:
    st.subheader("Current inputs & state")
    st.write(f"Step: {st.session_state.step}")
    st.write(f"Number of members: {len(st.session_state.members)}")
    if st.session_state.members:
        st.write("Members (stored in state):")
        for i, m in enumerate(st.session_state.members, start=1):
            st.write(f"{i}. {m['name']} — ₹{m['salary']}")
    st.write(f"EMI entered: ₹{st.session_state.emi}")
    st.write(f"Savings entered: ₹{st.session_state.savings}")
    if st.session_state.result:
        st.write("---")
        st.subheader("Last result")
        r = st.session_state.result
        st.write(f"Remaining: ₹{r['remaining']}")