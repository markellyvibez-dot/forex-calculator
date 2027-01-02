import streamlit as st
st.title("Mark Elly PSC Trading App")
st.caption("Trade smart. Risk smart.")
pair = st.selectbox("pair",["EURUSD", "GBPUSD", "USDJPY", "XAUUSD (Gold)", "BTCUSD"])
account=st.number_input("Account$",value=50.0)
risk_percent=st.number_input("Risk%",value=1.0)
sl_pips=st.number_input("Stop Loss pips", value=10.0)
tp_pips=st.number_input("Take Profit pips",value=20.0)
direction = st.selectbox("Direction", ["Buy", "Sell"])
entry = st.number_input("Entry Price", value=0.0, format="%.5f")
risk_money=account* risk_percent /100
pip_value = 100 if pair == "Gold (XAUUSD)" else 10
lot=risk_money/(sl_pips*pip_value)
st.write("Risk money:$",risk_money)
st.write("Lot size:", round(lot,2))
reward_money=lot*tp_pips*pip_value
rr=tp_pips/sl_pips
sl_dist = sl_pips if pip_value ==100 else sl_pips * 0.0001
tp_dist = tp_pips if pip_value == 100 else tp_pips * 0.0001
sl_price = entry - sl_dist if direction == "Buy" else entry + sl_dist
tp_price = entry + tp_dist if direction == "Buy" else entry - tp_dist
st.write("Profit if TP hits:$",round(reward_money,2))
st.write("Risk:Reward 1:",round(rr,2))
st.write("SL_ price:", round(sl_price,5))
st.write("TP_ price:", round(tp_price,5))
if rr<1.5:
 st.error("Bad trade! Risk: Reward too low")
else:
 st.success("Good trade! Risk:Reward is okey")
 st.subheader("Trade Visual")
 if direction == "Buy":
  st.write("TP:", tp_price)
  st.write("Entry:", entry)
  st.write("SL:", sl_price)
 else:
  st.write("SL:", sl_price)
  st.write("Entry:", entry)
  st.write("TP:", tp_price)
 if direction =="Buy":
    st.line_chart([tp_pips,0,-sl_pips])
 else:
  st.line_chart([sl_pips,0,-tp_pips])
 rr = tp_pips / sl_pips
 st.write("Risk:Reward = 1:", round(rr, 2))
profit = risk_money * rr
st.subheader("$ potential profit")
st.write("profit at TP: $", round(profit, 2))
if rr >= 2:
 st.success("Good trade: RR is 1:2 or better")
elif rr >= 1.5:
 st.warning("Okey trade: RR is fair")
else:
 st.error("poor trade: RR is too low")
 st.subheader("Margin Calculator")
 leverage = st.selectbox("Leverage",[10, 20, 50, 100, 200, 500])
 contract = 100 if "Gold" in pair else 1 if pair == "BTCUSD" else 100000
 price = 1 if pair == "USDJPY" else entry
 margin = lot * contract * price / leverage
 st.write("Margin required: $", round(margin, 2))
 st.write("Free margin: $", round(balance - margin, 2))
