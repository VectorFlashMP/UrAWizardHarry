from django.db import models


# Students Table 
class Wizard(models.Model):
    student_id = models.TextField(db_column='StudentID', blank=True, null=True) #my csv wasn't uploaded properly so it may
# have null values 
    first_name = models.TextField()
    last_name = models.TextField()
    house = models.TextField(blank=True, null=True)

    class Meta: #to override django naming conventions and ensure that the students table I made get seen
#Self note: look into Meta Class documentation at some point, it can apparently enforce a lot of global invariants/constraints 
        db_table = 'Students'
        managed = False #table already exixts, managed by default is true which means it could make this table itself if it
#doesn't see it

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.house})"


# Courses Table 
class Courses(models.Model):
    course_code = models.TextField(db_column='Course Code', blank=True, null=True)
    course_title = models.TextField(db_column='Course Title', blank=True, null=True)

    class Meta:
        db_table = 'Courses'
        managed = False

    def __str__(self):
        return self.course_title


# Enrollments table 
class Enrollment(models.Model):
    student_id = models.TextField()
    course_1 = models.TextField()
    course_2 = models.TextField()
    course_3 = models.TextField()

    class Meta:
        db_table = 'Enrollments'
        managed = False

    def __str__(self):
        return f"{self.student_id}: {self.course_1}, {self.course_2}, {self.course_3}"

