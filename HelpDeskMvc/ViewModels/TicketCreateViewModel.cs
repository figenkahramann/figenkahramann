using System.ComponentModel.DataAnnotations;
using HelpDeskMvc.Models;

namespace HelpDeskMvc.ViewModels
{
    public class TicketCreateViewModel
    {
        [Required]
        [StringLength(120)]
        [Display(Name = "Başlık")]
        public string Title { get; set; }

        [Required]
        [StringLength(1500)]
        [Display(Name = "Açıklama")]
        public string Description { get; set; }

        [Display(Name = "Kategori")]
        public TicketCategory Category { get; set; }

        [Display(Name = "Öncelik")]
        public TicketPriority Priority { get; set; }

        [Required]
        [StringLength(100)]
        [Display(Name = "Talep Sahibi")]
        public string RequesterName { get; set; }

        [Required]
        [StringLength(100)]
        [EmailAddress]
        [Display(Name = "E-posta")]
        public string RequesterEmail { get; set; }
    }
}
