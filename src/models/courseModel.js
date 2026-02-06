const courses = [
  {
    id: 1,
    title: 'Sıfırdan Node.js ile Web Geliştirme',
    instructor: 'Ahmet Yılmaz',
    price: 499,
    rating: 4.7,
    category: 'Web Geliştirme',
    students: 8421,
    image: 'https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800'
  },
  {
    id: 2,
    title: 'React ile Modern Frontend Uygulamaları',
    instructor: 'Elif Demir',
    price: 579,
    rating: 4.8,
    category: 'Frontend',
    students: 6350,
    image: 'https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=800'
  },
  {
    id: 3,
    title: 'Python ile Veri Analizi ve Pandas',
    instructor: 'Mehmet Kaya',
    price: 449,
    rating: 4.6,
    category: 'Veri Bilimi',
    students: 7190,
    image: 'https://images.unsplash.com/photo-1516116216624-53e697fedbea?w=800'
  }
];

function getAllCourses(search = '') {
  const query = search.toLowerCase().trim();

  if (!query) return courses;

  return courses.filter((course) =>
    [course.title, course.instructor, course.category]
      .join(' ')
      .toLowerCase()
      .includes(query)
  );
}

function getCourseById(id) {
  return courses.find((course) => course.id === Number(id));
}

module.exports = {
  getAllCourses,
  getCourseById
};
