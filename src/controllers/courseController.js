const courseModel = require('../models/courseModel');

function homePage(req, res) {
  const search = req.query.search || '';
  const courses = courseModel.getAllCourses(search);

  res.render('courses/index', {
    title: 'Udemy Benzeri MVC Kurs Platformu',
    courses,
    search
  });
}

function courseDetail(req, res) {
  const course = courseModel.getCourseById(req.params.id);

  if (!course) {
    return res.status(404).render('layouts/error', {
      title: 'Kurs Bulunamadı'
    });
  }

  return res.render('courses/detail', {
    title: course.title,
    course
  });
}

module.exports = {
  homePage,
  courseDetail
};
