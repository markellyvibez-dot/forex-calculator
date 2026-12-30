import streamlit as st
st.title("My Trading App")
pair = st.selectbox("pair",["Forex", "Gold (XAUUSD)"])
account=st.number_input("Account$",value=50.0)
risk_percent=st.number_input("Risk%",value=1.0)
sl_pips=st.number_input("Stop Loss pips", value=10.0)
tp_pips=st.number_input("Take Profit pips",value=20.0)
risk_money=account* risk_percent /100
pip_value = 100 if pair == "Gold (XAUUSD)" else 10
lot=risk_money/(sl_pips*pip_value)
st.write("Risk money:$",risk_money)
st.write("Lot size:", round(lot,2))
reward_money=lot*tp_pips*pip_value
rr=tp_pips/sl_pips
st.write("Profit if TP hits:$",round(reward_money,2))
st.write("Risk:Reward 1:",round(rr,2))
if rr<1.5:
 st.error("Bad trade! Risk: Reward too low")
else:
 st.success("Good trade! Risk:Reward is okey")
