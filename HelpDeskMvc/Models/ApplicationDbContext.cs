using System.Data.Entity;

namespace HelpDeskMvc.Models
{
    public class ApplicationDbContext : DbContext
    {
        public ApplicationDbContext() : base("HelpDeskConnection")
        {
        }

        public DbSet<Ticket> Tickets { get; set; }
        public DbSet<TicketComment> TicketComments { get; set; }
    }
}
