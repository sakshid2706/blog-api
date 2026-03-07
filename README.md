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

#Features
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
   <img width="200" height="100" alt="image" src="https://github.com/user-attachments/assets/0015faaa-808d-4f83-9bef-93b1e652bee9" />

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

   
<img width="1138" height="368" alt="image" src="https://github.com/user-attachments/assets/bdbda473-ae2e-48da-b213-8387e274c4fb" />

       
 
    
