# CloudCart — Production-Style DevOps E-Commerce Platform

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/)
[![Node.js](https://img.shields.io/badge/node.js-20+-green.svg)](https://nodejs.org/)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)

## 📋 Project Overview

CloudCart is a full-stack e-commerce platform designed to demonstrate enterprise-grade development practices and DevOps methodologies. Built as a portfolio project, it showcases modern web development, scalable architecture, and production-ready deployment strategies.

### Why CloudCart?
- **Learning Platform**: Demonstrates end-to-end software development lifecycle
- **DevOps Showcase**: Ready for containerization, orchestration, and CI/CD pipelines
- **Production Standards**: Implements security, monitoring, and scalability best practices
- **Portfolio Piece**: Professional-grade codebase suitable for engineering interviews

### DevOps Goals
- Containerization with Docker
- Orchestration with Kubernetes
- Infrastructure as Code with Terraform
- CI/CD with Azure DevOps/GitHub Actions
- Monitoring with Prometheus & Grafana
- Security scanning and compliance

## ✨ Features

### Core E-Commerce Functionality
- 🔐 **User Authentication** - JWT-based secure login/registration
- 🛍️ **Product Catalog** - Dynamic product listing with search/filtering
- 🛒 **Shopping Cart** - Persistent cart with real-time updates
- 💳 **Checkout Flow** - Secure order processing and confirmation
- 📊 **Order Management** - Order history and status tracking

### Technical Features
- 🔌 **RESTful API** - Well-documented Flask REST API
- 🎨 **Modern UI** - Responsive React frontend with premium design
- 🗄️ **Database Integration** - PostgreSQL with SQLAlchemy ORM
- 🧪 **Testing Suite** - Comprehensive API and unit tests
- 🔒 **Security** - Password hashing, input validation, CORS

### DevOps Readiness
- 🐳 **Docker Support** - Multi-container application setup
- ☸️ **Kubernetes Ready** - Helm charts and deployment manifests
- 🚀 **CI/CD Pipeline** - Automated build, test, and deployment
- 📈 **Monitoring** - Prometheus metrics and Grafana dashboards
- 🏗️ **Infrastructure** - Terraform modules for cloud deployment

## 🛠 Tech Stack

### Frontend
- **React 18** - Modern component-based UI framework
- **Vite** - Fast build tool and development server
- **Axios** - HTTP client for API communication
- **Tailwind CSS** - Utility-first CSS framework
- **Heroicons** - Beautiful hand-crafted SVG icons

### Backend
- **Flask** - Lightweight Python web framework
- **SQLAlchemy** - ORM for database operations
- **Flask-JWT-Extended** - JWT token management
- **PostgreSQL** - Robust relational database
- **Marshmallow** - Data serialization and validation

### DevOps & Infrastructure
- **Docker** - Containerization platform
- **Docker Compose** - Multi-container orchestration
- **Kubernetes** - Container orchestration
- **Azure DevOps** - CI/CD and project management
- **Terraform** - Infrastructure as Code
- **Prometheus** - Metrics collection
- **Grafana** - Visualization and monitoring

## 📁 Project Structure

```
cloudcart/
├── frontend/                    # React application
│   ├── public/                  # Static assets
│   ├── src/
│   │   ├── components/          # Reusable UI components
│   │   ├── pages/              # Page components
│   │   │   ├── LoginPage.jsx
│   │   │   ├── RegisterPage.jsx
│   │   │   ├── HomePage.jsx
│   │   │   └── ...
│   │   ├── services/           # API service layer
│   │   ├── routes/             # Routing configuration
│   │   ├── hooks/              # Custom React hooks
│   │   ├── context/            # React context providers
│   │   ├── styles/             # Global styles
│   │   ├── utils/              # Utility functions
│   │   ├── App.jsx             # Main app component
│   │   └── main.jsx            # React entry point
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
├── backend/                     # Flask application
│   ├── app/
│   │   ├── __init__.py         # App factory
│   │   ├── api/                # API blueprints
│   │   │   ├── __init__.py
│   │   │   ├── auth.py         # Authentication endpoints
│   │   │   ├── products.py     # Product endpoints
│   │   │   ├── cart.py         # Cart endpoints
│   │   │   ├── checkout.py     # Checkout endpoints
│   │   │   └── health.py       # Health check
│   │   ├── models/             # Database models
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── product.py
│   │   │   ├── cart_item.py
│   │   │   └── order.py
│   │   ├── services/           # Business logic
│   │   ├── utils/              # Helper functions
│   │   ├── config/             # Configuration
│   │   └── extensions/         # Flask extensions
│   ├── tests/                  # Test suite
│   ├── requirements.txt
│   ├── run.py                  # Application entry point
│   └── migrations.py           # Database migration script
├── docker/                     # Docker configurations
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   └── docker-compose.yml
├── k8s/                        # Kubernetes manifests
│   ├── frontend-deployment.yml
│   ├── backend-deployment.yml
│   ├── ingress.yml
│   └── configmap.yml
├── terraform/                  # Infrastructure as Code
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── .github/workflows/          # CI/CD pipelines
│   └── ci-cd.yml
├── docs/                       # Documentation
├── .env.example                # Environment variables template
├── docker-compose.yml          # Local development setup
├── LICENSE
└── README.md
```

## 📋 Prerequisites

Before running CloudCart locally, ensure you have the following installed:

- **Node.js** 20+ - [Download](https://nodejs.org/)
- **Python** 3.12+ - [Download](https://www.python.org/)
- **PostgreSQL** 16+ - [Download](https://www.postgresql.org/)
- **Docker** 24+ - [Download](https://www.docker.com/)
- **Git** - [Download](https://git-scm.com/)

### Optional Tools
- **VS Code** - Recommended IDE
- **Postman** - API testing
- **pgAdmin** - Database management

## 🔧 Environment Variables

### Backend (.env)
Create `backend/.env` file:

```bash
# Flask Configuration
FLASK_ENV=development
FLASK_APP=run.py

# Database
DATABASE_URL=postgresql://username:password@localhost:5432/cloudcart

# JWT Security
JWT_SECRET_KEY=your-super-secure-jwt-secret-key-here

# CORS (for development)
CORS_ORIGINS=http://localhost:5173
```

### Frontend (.env)
Create `frontend/.env` file:

```bash
# API Configuration
VITE_API_BASE_URL=http://localhost:5000/api

# Optional: Analytics, etc.
# VITE_ANALYTICS_ID=your-analytics-id
```

## 🚀 Local Development Setup

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up database:**
   ```bash
   python migrations.py
   ```

6. **Run the Flask server:**
   ```bash
   python run.py
   ```

   Backend will be available at: `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

   Frontend will be available at: `http://localhost:5173`

## 🔄 Running Frontend and Backend Together

CloudCart uses a microservices architecture where frontend and backend run as separate services:

```
┌─────────────────┐    HTTP Requests    ┌─────────────────┐
│   Frontend      │ ──────────────────► │   Backend API   │
│   (React)       │                     │   (Flask)       │
│   localhost:5173│                     │   localhost:5000│
└─────────────────┘                     └─────────────────┘
         │                                       │
         └───────────────────────────────────────┼─────────►
                                                 │
                                        ┌────────▼─────────┐
                                        │   PostgreSQL     │
                                        │   localhost:5432 │
                                        └──────────────────┘
```

### Architecture Flow:
1. **Frontend** serves the React application
2. **Backend** provides REST API endpoints
3. **Database** stores application data
4. **CORS** enables cross-origin requests

### Development Workflow:
- Frontend communicates with backend via `VITE_API_BASE_URL`
- Backend handles authentication, business logic, and data persistence
- All API calls include proper error handling and loading states

## 🐳 Docker Setup

CloudCart includes Docker configurations for containerized development and deployment.

### Using Docker Compose

1. **Ensure Docker is running** on your system

2. **Build and start all services:**
   ```bash
   docker-compose up --build
   ```

3. **Access the application:**
   - Frontend: `http://localhost:3000`
   - Backend API: `http://localhost:5000`
   - Database: `localhost:5432`

### Docker Services

- **frontend**: React application with Vite
- **backend**: Flask API with Gunicorn
- **db**: PostgreSQL database
- **nginx**: Reverse proxy (optional)

### Individual Container Commands

```bash
# Build specific service
docker-compose build backend

# Run only database
docker-compose up db

# View logs
docker-compose logs -f frontend
```

## 📡 API Endpoints

### Authentication Endpoints

#### POST `/api/auth/register`
Register a new user account.

**Request:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "message": "Registration successful."
}
```

#### POST `/api/auth/login`
Authenticate user and receive JWT token.

**Request:**
```json
{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com"
  }
}
```

### Product Endpoints

#### GET `/api/products`
Retrieve all active products.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "inventory": 10,
    "is_active": true
  }
]
```

#### GET `/api/products/{id}`
Get details of a specific product.

### Cart Endpoints

#### GET `/api/cart`
Get current user's cart items.

#### POST `/api/cart`
Add item to cart.

**Request:**
```json
{
  "product_id": 1,
  "quantity": 2
}
```

### Checkout Endpoints

#### POST `/api/checkout`
Process order from cart items.

### Health Check

#### GET `/health`
Application health status.

**Response:**
```json
{
  "status": "ok"
}
```

## 🧪 Testing

CloudCart includes comprehensive testing for backend API endpoints.

### Running Tests

```bash
# Navigate to backend directory
cd backend

# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_health.py -v

# Run with coverage
python -m pytest tests/ --cov=app --cov-report=html
```

### Test Structure
- **Unit Tests**: Individual function/component testing
- **Integration Tests**: API endpoint testing
- **Database Tests**: Model and query testing

## 🔮 Future DevOps Enhancements

CloudCart is designed for production deployment with enterprise-grade DevOps practices:

### 🚀 Deployment & Orchestration
- **Kubernetes**: Container orchestration with Helm charts
- **Istio**: Service mesh for traffic management
- **ArgoCD**: GitOps continuous deployment

### ☁️ Infrastructure as Code
- **Terraform**: Azure/AWS infrastructure provisioning
- **Azure Resource Manager**: Cloud resource templates
- **Infrastructure Modules**: Reusable deployment components

### 📊 Monitoring & Observability
- **Prometheus**: Metrics collection and alerting
- **Grafana**: Dashboard visualization
- **ELK Stack**: Centralized logging
- **Jaeger**: Distributed tracing

### 🔄 CI/CD Pipelines
- **Azure DevOps**: Build, test, and deployment pipelines
- **GitHub Actions**: Alternative CI/CD workflows
- **Automated Testing**: Integration and E2E test suites

### 🔒 Security & Compliance
- **Security Scanning**: Container and code vulnerability scans
- **Secret Management**: Azure Key Vault integration
- **Compliance**: SOC 2, GDPR, and security best practices

## 📸 Screenshots

### Application Screenshots
*Coming soon - Login Page*
![Login Page](./docs/screenshots/login.png)

*Coming soon - Product Dashboard*
![Dashboard](./docs/screenshots/dashboard.png)

### DevOps Screenshots
*Coming soon - Kubernetes Dashboard*
![Kubernetes](./docs/screenshots/kubernetes.png)

*Coming soon - CI/CD Pipeline*
![Pipeline](./docs/screenshots/pipeline.png)

*Coming soon - Grafana Monitoring*
![Grafana](./docs/screenshots/grafana.png)

## 🔧 Troubleshooting

### Common Issues

#### CORS Errors
**Problem:** Frontend can't communicate with backend API
**Solution:**
- Ensure backend CORS_ORIGINS includes frontend URL
- Check VITE_API_BASE_URL in frontend .env
- Verify both services are running on correct ports

#### Database Connection Issues
**Problem:** Backend can't connect to PostgreSQL
**Solution:**
- Verify PostgreSQL is running: `brew services list` (macOS)
- Check DATABASE_URL in backend .env
- Ensure database exists: `createdb cloudcart`

#### Port Conflicts
**Problem:** Services can't start due to occupied ports
**Solution:**
- Change ports in configuration files
- Kill conflicting processes: `lsof -ti:5000 | xargs kill`
- Use Docker for isolated port management

#### Docker Issues
**Problem:** Containers fail to start
**Solution:**
- Clear Docker cache: `docker system prune -a`
- Rebuild images: `docker-compose build --no-cache`
- Check Docker Desktop is running

#### Node.js/Python Version Issues
**Problem:** Dependencies fail to install
**Solution:**
- Update Node.js to 20+
- Update Python to 3.12+
- Clear npm cache: `npm cache clean --force`
- Clear pip cache: `pip cache purge`

### Getting Help
- Check application logs in terminal/Docker
- Verify environment variables are set correctly
- Ensure all prerequisites are installed
- Review API documentation for correct request formats

## 👨‍💻 Author

**Sudipta Mohanty**
- **GitHub**: [Your GitHub Profile](https://github.com/yourusername)
- **LinkedIn**: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)
- **Portfolio**: [Your Portfolio Website](https://yourportfolio.com)

*CloudCart was built as a demonstration of modern full-stack development and DevOps practices. Feel free to reach out for questions or collaboration opportunities.*

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- React and Flask communities for excellent documentation
- Open source contributors for the amazing tools used
- DevOps community for best practices and inspiration
