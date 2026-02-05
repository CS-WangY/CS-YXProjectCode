using SqlSugar;
using System;
using System.Collections.Generic;
using System.Data;
using System.Linq;
using WebFirst.Entities;
namespace WebFirst.Services
{
    public class DBManager : Repository<DBManager>
    {
        //当前类已经继承了 Repository 增、删、查、改的方法
        //这里面写的代码不会给覆盖,如果要重新生成请删除 UserManager.cs
        public DataTable GetDataTable(string sql, object para)
        {
            var data1 = Db.Ado.GetDataTable(sql, para);
            return data1;
        }
        public string CreateDB()
        {
            Db.DbMaintenance.CreateDatabase();
            Type[] types = typeof(User).Assembly.GetTypes()
.Where(it => it.FullName.Contains("WebFirst.Entities."))//命名空间过滤，当然你也可以写其他条件过滤
.ToArray();
            Db.CodeFirst.SetStringDefaultLength(200).InitTables(types);//根据types创建表
            return "创建库成功！";
        }
        public string InsertDB()
        {
            Db.Insertable<User>(new { FID=1,Code="00",FName="admin"}).ExecuteCommand();
            return "初始化数据成功！";
        }
        public void getcolmnu()
        {
            Type[] types = typeof(User).Assembly.GetTypes()
.Where(it => it.FullName.Contains("WebFirst.Entities."))//命名空间过滤，当然你也可以写其他条件过滤
.ToArray();
            var entityInfo = Db.EntityMaintenance.GetEntityInfo(types[0]);

            Console.WriteLine(entityInfo.DbTableName);//输出表名
        }
    }
}