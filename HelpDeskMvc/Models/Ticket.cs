using System;
using System.ComponentModel.DataAnnotations;

namespace HelpDeskMvc.Models
{
    public class Ticket
    {
        public int Id { get; set; }

        [Required]
        [StringLength(120)]
        public string Title { get; set; }

        [Required]
        [StringLength(1500)]
        public string Description { get; set; }

        [Required]
        public TicketCategory Category { get; set; }

        [Required]
        public TicketPriority Priority { get; set; }

        [Required]
        public TicketStatus Status { get; set; }

        [StringLength(100)]
        public string RequesterName { get; set; }

        [StringLength(100)]
        [EmailAddress]
        public string RequesterEmail { get; set; }

        public DateTime CreatedAt { get; set; }
        public DateTime? ClosedAt { get; set; }
    }

    public enum TicketCategory
    {
        Yazilim = 1,
        Donanim = 2,
        ErisimYetki = 3,
        Ag = 4,
        Diger = 5
    }

    public enum TicketPriority
    {
        Dusuk = 1,
        Orta = 2,
        Yuksek = 3,
        Kritik = 4
    }

    public enum TicketStatus
    {
        Acik = 1,
        Islemde = 2,
        Beklemede = 3,
        Cozuldu = 4,
        Kapatildi = 5
    }
}
