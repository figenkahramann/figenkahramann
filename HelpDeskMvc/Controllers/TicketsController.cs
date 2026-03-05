using System;
using System.Data.Entity;
using System.Linq;
using System.Net;
using System.Threading.Tasks;
using System.Web.Mvc;
using HelpDeskMvc.Models;
using HelpDeskMvc.ViewModels;

namespace HelpDeskMvc.Controllers
{
    public class TicketsController : Controller
    {
        private readonly ApplicationDbContext _db = new ApplicationDbContext();

        public async Task<ActionResult> Index()
        {
            var tickets = await _db.Tickets
                .OrderByDescending(t => t.CreatedAt)
                .ToListAsync();

            return View(tickets);
        }

        public ActionResult Create()
        {
            return View(new TicketCreateViewModel());
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<ActionResult> Create(TicketCreateViewModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            var ticket = new Ticket
            {
                Title = model.Title,
                Description = model.Description,
                Category = model.Category,
                Priority = model.Priority,
                Status = TicketStatus.Acik,
                RequesterName = model.RequesterName,
                RequesterEmail = model.RequesterEmail,
                CreatedAt = DateTime.UtcNow
            };

            _db.Tickets.Add(ticket);
            await _db.SaveChangesAsync();

            TempData["Success"] = "Talep başarıyla oluşturuldu.";
            return RedirectToAction("Index");
        }

        public async Task<ActionResult> Details(int? id)
        {
            if (id == null)
            {
                return new HttpStatusCodeResult(HttpStatusCode.BadRequest);
            }

            var ticket = await _db.Tickets.FindAsync(id.Value);
            if (ticket == null)
            {
                return HttpNotFound();
            }

            return View(ticket);
        }

        public async Task<ActionResult> Edit(int? id)
        {
            if (id == null)
            {
                return new HttpStatusCodeResult(HttpStatusCode.BadRequest);
            }

            var ticket = await _db.Tickets.FindAsync(id.Value);
            if (ticket == null)
            {
                return HttpNotFound();
            }

            return View(ticket);
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<ActionResult> Edit(Ticket model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            if (model.Status == TicketStatus.Kapatildi || model.Status == TicketStatus.Cozuldu)
            {
                model.ClosedAt = model.ClosedAt ?? DateTime.UtcNow;
            }

            _db.Entry(model).State = EntityState.Modified;
            await _db.SaveChangesAsync();

            TempData["Success"] = "Talep güncellendi.";
            return RedirectToAction("Details", new { id = model.Id });
        }

        protected override void Dispose(bool disposing)
        {
            if (disposing)
            {
                _db.Dispose();
            }
            base.Dispose(disposing);
        }
    }
}
