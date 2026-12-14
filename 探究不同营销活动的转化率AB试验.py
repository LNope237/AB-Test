import pandas as pd
import statsmodels.stats.proportion as ssp
data2=pd.read_csv('D:\Audience Expansion\effect_tb.csv')
data2.columns=['dt','user_id','label','dmp_id']
#查看数据行列
print("data2数据行列数：",data2.shape)
#查看用户id中唯一值
print("data2中user_id唯一数：",data2.user_id.nunique())
#查看用户id重复值个数
print("data2的重复数：",data2.user_id.duplicated().sum())
#查看user_id重复数据的具体情况
dup2=data2.loc[data2.user_id.duplicated(keep=False)]
print('data2重复数据：',dup2.head(10))
#重复数据是dmp_id不同，即不同的活动,不需要删除
#检查是否有空值
print(data2.isnull().sum())
#检查完毕，没有空值
#开始算不同dem_id的转化率
n1=(data2['dmp_id']==1).sum()#方案1为对照组
n2=(data2['dmp_id']==2).sum()
n3=(data2['dmp_id']==3).sum()
click1=((data2['label']==1)&(data2['dmp_id']==1)).sum()
click2=((data2['label']==1)&(data2['dmp_id']==2)).sum()
click3=((data2['label']==1)&(data2['dmp_id']==3)).sum()
p1=click1/n1
p2=click2/n2
p3=click3/n3
print("方案1的点击率为：",round(p1,4))
print("方案2的点击率为：",round(p2,4))
print("方案3的点击率为：",round(p3,4))

#开始Z检验，看转化率是否真的与不同方案相关
#方案1和方案2
dataz1=pd.DataFrame({"converted":[click1,click2],"total":[n1,n2]})
z_score,p_value=ssp.proportions_ztest(count=dataz1.converted,nobs=dataz1.total,alternative="smaller")
print("方案1和方案2的Z值为：",z_score)
print("方案1和方案2的P值为：",p_value)
print("有证据说明方案2能有效提升的转化率" if p_value<0.05 else"不能说明方案2有效提升的转化率")
#方案1和方案3
dataz2=pd.DataFrame({"converted":[click1,click3],"total":[n1,n3]})
z_score,p_value=ssp.proportions_ztest(count=dataz2.converted,nobs=dataz2.total,alternative="smaller")
print("方案1和方案3的Z值为：",z_score)
print("方案1和方案3的P值为：",p_value)
print("有证据说明方案3能有效提升的转化率" if p_value<0.05 else"不能说明方案3有效提升的转化率")