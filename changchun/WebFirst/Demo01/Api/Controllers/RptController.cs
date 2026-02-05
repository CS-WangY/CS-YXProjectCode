using Microsoft.AspNetCore.Mvc;

namespace WebFirst.Api.Controllers
{
    public class RptController : Controller
    {
        public IActionResult Index()
        {
            return View();
        }
    }
}
