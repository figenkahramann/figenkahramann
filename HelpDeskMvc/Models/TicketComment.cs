using System;
using System.ComponentModel.DataAnnotations;

namespace HelpDeskMvc.Models
{
    public class TicketComment
    {
        public int Id { get; set; }
        public int TicketId { get; set; }

        [Required]
        [StringLength(1000)]
        public string CommentText { get; set; }

        [StringLength(100)]
        public string AddedBy { get; set; }

        public DateTime AddedAt { get; set; }

        public virtual Ticket Ticket { get; set; }
    }
}
