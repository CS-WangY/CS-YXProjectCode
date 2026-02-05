using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Configuration;
using MySqlX.XDevAPI.CRUD;
using Org.BouncyCastle.Asn1.X509;
using SqlSugar;
using System;
using System.Collections.Generic;
using System.Data;
using System.Linq;
using System.Reflection;
using System.Runtime.CompilerServices;
using WebFirst.Api.Models;
using WebFirst.Entities;
using WebFirst.Services;

namespace WebFirst.Api.Controllers
{
    [Route("api/[controller]")]
    [ApiController]
    public class DBController : ControllerBase
    {
        private DBManager m = new DBManager();
        /***进入模版管理可以修改模版***/
        /// <summary>
        /// 创建数据库
        /// </summary>
        /// <returns></returns>
        [Route("CreateDB"), HttpGet]
        public string CreateDB()
        {
            return m.CreateDB();
        }
        /// <summary>
        /// 获取实体提供菜单
        /// </summary>
        /// <returns></returns>
//        [Route("GetMenu"), HttpGet]
//        public List<MenuList> GetMenu()
//        {
//            List<MenuList> menuList = new List<MenuList>();

//            Type[] types = typeof(User).Assembly.GetTypes()
//.Where(it => it.FullName.Contains("WebFirst.Entities."))
//.ToArray();
//            foreach (var item in types)
//            {
//                if (item.IsDefined(typeof(WebFirst.ExtensionModels.MenuAttribute), true))
//                {
//                    var Attr = item.GetCustomAttribute<WebFirst.ExtensionModels.MenuAttribute>();
//                    MenuList menu = new MenuList();
//                    menu.index=Attr.index;
//                    menu.name = Attr.title;
//                    menuList.Add(menu);
//                }
//            }
//            return menuList.OrderBy(x=>x.index).ToList();
//        }

        //[Route("GetDisposalLedger"),HttpGet]
        //public DataTable GetDisposalLedger()
        //{
        //    string sSql = "select * from t_MedicalOrg";
        //    return m.GetDataTable(sSql, null);
        //}
        //[Route("InsertDB"),HttpGet]
        //public string InsertDB()
        //{
        //    m.getcolmnu();
        //    return m.InsertDB();
        //}

    }
}
