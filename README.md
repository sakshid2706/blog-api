# Flask Blogging Platform REST API

A secure RESTful backend service for a blogging platform built using Flask.
The API allows users to register, authenticate using JWT tokens, and create and manage blog posts.

This project demonstrates backend concepts like:
* RESTful API design
* JWT-based authentication
* Role-based access control
* Secure password hashing
* Database modeling with SQLAlchemy
* Pagination and query filtering
* Ownership-based authorization

# Features
- User Management
  * Register new User
  * Secure login with JWT authentication
  * Password hashing for secure credential storage
  * Retrieve, update, and delete user accounts
  * Email uniqueness validation
- Post Management
  * Create Blog Post
  * Retrieve all posts
  * Retrieve posts created by authenticated user
  * Delete posts with ownership validation
- Authentication and Authorization
  * JWT-based authentication
  * Role-based access control for admin endpoints
  * Protected endpoints requiring authentication
- Pagination
  * Offset/limit pagination for public post listing
  * Page-based pagination for user-specific posts
  * Maximum query limit enforcement
- Security
  * Password hashing using Werkzeug
  * Identity verification using JWT tokens
  * Post ownership enforced via JWT identity

# Tech Stack
### Backend
* Python
* Flask

### Database
* SQLite
* SQLAlchemy ORM

### Authentication
* Flask-JWT-Extended

### Security
* Werkzeug password hashing

# Database Schema
<img width="500" height="300" alt="image" src="https://github.com/user-attachments/assets/424e5c23-e537-4f24-b935-40cb55c2c204" />
One user can have many posts (one to many relationship)


# API Endpoints

POST   /register
POST   /login
GET    /profile

GET    /users
GET    /users/<id>
POST   /users
PUT    /users/<id>
DELETE /users/<id>

GET    /posts
POST   /posts
DELETE /posts/<post_id>

GET    /myposts

GET    /admin-only

# API Endpoints
## 1) Register User
   ### Endpoint
   POST /register

   ### Command
   % curl -X POST http://127.0.0.1:5000/register \
   -H "Content-Type: application/json" \
   -d '{"username":"sakshi","email":"sakshi@test.com","password":"password123"}'

   ### Output
   {
     "message": "User registered"
   }
   <img width="400" height="250" alt="image" src="https://github.com/user-attachments/assets/0015faaa-808d-4f83-9bef-93b1e652bee9" />

 ## 2) Login (Get JWT Token)
   ### Endpoint
   POST /login

   ### Output
   "access_token": "eyJhbGciOiJIU..",
   "user": {
     "id": 5,
     "role": "user"
   }
 }

 ## 3) Create POST 
   ### Endpoint
   POST /posts


   ### Command
   curl -X POST http://127.0.0.1:5000/posts \
   -H "Authorization: Bearer $TOKEN" \
   -H "Content-Type: application/json" \
   -d '{
   "title": "Blog API",      
   "content": "This Project has Authentication, Pagination etc features"
   }'
   {
     "message": "Post created successfully",
     "post_id": 8
   }

## 4) Get All Posts
   ### Endpoint
   GET /posts

   ## Command and Output
   curl "http://127.0.0.1:5000/posts?limit=8&offset=0"
 {
   "count": 7,
   "posts": [
     {
       "content": "This Project has Authentication, Pagination etc features",
       "id": 8,
       "title": "Blog API",
       "user_id": 5
     },
     {
       "content": "This movie has 3 parts.",
       "id": 7,
       "title": "Narnia",
       "user_id": 6
     },
   
   <img width="300" height="250" alt="image" src="https://github.com/user-attachments/assets/bdbda473-ae2e-48da-b213-8387e274c4fb" />


 ## 5) Retrieve my posts
   ### Endpoint
   GET /myposts?page=1&per_page=5

   ## Command and Output
   url -X GET "http://127.0.0.1:5000/myposts?page=1&per_page=5" \
-H "Authorization: Bearer $TOKEN"
{
  "current_page": 1,
  "posts": [
    {
    "content": "GoodReads give you good recommendations",
    "id": 6,
    "title": "When you read"
    },
    {
    "content": "This Project has Authentication, Pagination etc features",
    "id": 8,
    "title": "Blog API"
    }
    ],
  "total_pages": 1,
  "total_posts": 2
}

 ## 6) Delete Post (Ownership Check)
 ### Endpoint
 DELETE /posts/1

 ### Command and output
 curl -X DELETE http://127.0.0.1:5000/posts/1 \
-H "Authorization: Bearer $TOKEN"
{
  "message": "You are not allowed to delete this post"
}

Output when the owner of the post is logged in and hits endpoint
curl -X DELETE http://127.0.0.1:5000/posts/1 \
-H "Authorization: Bearer $TOKEN"
{
  "message": "Post deleted successfully"
}


## 7) Access admin Endpoint
### Endpoint
/admin-only

### Command and Output
curl -X GET http://127.0.0.1:5000/admin-only \
-H "Authorization: Bearer $TOKEN"
{
  "message": "Welcome Admin"
}


## 8) Security
### Command and output
% curl -X POST http://127.0.0.1:5000/posts \
-H "Content-Type: application/json" \
-d '{"title":"hack","content":"test"}'
{
  "msg": "Missing Authorization Header"
}


# Future Improvement
* Post update endpoint
* API input validation using Pydantic/Marshmallow
* Unit and integration testing
* Docker containerization
* API documentation with Swagger/OpenAPI
* Search and filtering for posts
       
 
    
