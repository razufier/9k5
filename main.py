import streamlit as st, pandas as pd
df = pd.read_csv('data.csv')

st.title('Phan tich gia nah tai HN')

st.subheader('DS cac ngoi nha gia > 100 trieu/m2')
gia_100 = df[df['Giá bán/m2'] > 100]
st.dataframe(gia_100)

st.subheader('Quan co gia nha co nhat, thap nhat')
q_cao = df.groupby('Quận/Huyện')['Giá bán (tổng)'].max().idxmax()
q_thap = df.groupby('Quận/Huyện')['Giá bán (tổng)'].min().idxmin()
st.write(f'Quan co gia nha cao nhat: {q_cao}')
st.write(f'Quan co gia nha thap nhat: {q_thap}')

st.subheader('Loại hình nhà ở có giá cao nhát')
loai_cao = df.groupby('Loại hình nhà ở')['Giá bán (tổng)'].mean().idxmax
st.write(f'loại hình nhà ở có giá cao nhất: {loai_cao}')
st.subheader('Ngôi nhà đắt nhất, rẻ nhất')
dat_nhat = df.loc[df['Giá bán (tổng)'].idxmax()]
re_nhat = df.loc[df['Giá bán (tổng)'].idxmin()]
st.write('Ngôi nhà đắt nhất:')
st.write(dat_nhat)
st.write('Ngôi nhà rẻ nhất:')
st.write(re_nhat)
