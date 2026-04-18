# IncomeVerify - Income Verification Service for Self-Employed

Generate professional income verification reports by connecting your Stripe and other income sources. Perfect for self-employed professionals, freelancers, and contractors who need proof of income for mortgages, loans, and rental applications.

## 🎯 Problem We Solve

Traditional income verification is challenging for self-employed individuals. Banks and landlords often require weeks of complicated documentation. IncomeVerify aggregates your income data from multiple sources (Stripe, PayPal, etc.) and generates professional, standardized income verification reports in minutes.

## 🏗️ Architecture

```svg
<svg viewBox="0 0 800 600" xmlns="http://www.w3.org/2000/svg">
  <!-- Background -->
  <rect width="800" height="600" fill="#f8fafc"/>
  
  <!-- User Interface -->
  <rect x="50" y="50" width="160" height="100" fill="white" stroke="#374151" stroke-width="2" rx="8"/>
  <text x="130" y="70" font-family="Arial" font-size="14" text-anchor="middle" font-weight="bold">Frontend</text>
  <text x="130" y="90" font-family="Arial" font-size="11" text-anchor="middle">Next.js</text>
  <text x="130" y="105" font-family="Arial" font-size="11" text-anchor="middle">TypeScript</text>
  <text x="130" y="120" font-family="Arial" font-size="11" text-anchor="middle">TailwindCSS</text>
  
  <!-- API Gateway -->
  <rect x="320" y="50" width="160" height="100" fill="#dbeafe" stroke="#2563eb" stroke-width="2" rx="8"/>
  <text x="400" y="70" font-family="Arial" font-size="14" text-anchor="middle" font-weight="bold">API Layer</text>
  <text x="400" y="90" font-family="Arial" font-size="11" text-anchor="middle">FastAPI</text>
  <text x="400" y="105" font-family="Arial" font-size="11" text-anchor="middle">Python</text>
  <text x="400" y="120" font-family="Arial" font-size="11" text-anchor="middle">REST API</text>
  
  <!-- Database -->
  <rect x="590" y="50" width="160" height="100" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" rx="8"/>
  <text x="670" y="70" font-family="Arial" font-size="14" text-anchor="middle" font-weight="bold">Database</text>
  <text x="670" y="90" font-family="Arial" font-size="11" text-anchor="middle">PostgreSQL</text>
  <text x="670" y="105" font-family="Arial" font-size="11" text-anchor="middle">SQLAlchemy</text>
  <text x="670" y="120" font-family="Arial" font-size="11" text-anchor="middle">ORM Layer</text>
  
  <!-- External Services -->
  <rect x="50" y="200" width="120" height="80" fill="#ecfdf5" stroke="#10b981" stroke-width="2" rx="8"/>
  <text x="110" y="220" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold">Stripe</text>
  <text x="110" y="240" font-family="Arial" font-size="10" text-anchor="middle">Income Tracking</text>
  <text x="110" y="258" font-family="Arial" font-size="10" text-anchor="middle">Connect</text>
  
  <rect x="190" y="200" width="120" height="80" fill="#ecfdf5" stroke="#10b981" stroke-width="2" rx="8"/>
  <text x="250" y="220" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold">Clerk</text>
  <text x="250" y="240" font-family="Arial" font-size="10" text-anchor="middle">Authentication</text>
  <text x="250" y="258" font-family="Arial" font-size="10" text-anchor="middle">User Management</text>
  
  <rect x="330" y="200" width="120" height="80" fill="#f3f4f6" stroke="#6b7280" stroke-width="2" rx="8"/>
  <text x="390" y="220" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold">PDF Service</text>
  <text x="390" y="240" font-family="Arial" font-size="10" text-anchor="middle">Report Generation</text>
  <text x="390" y="258" font-family="Arial" font-size="10" text-anchor="middle">PDF Creation</text>
  
  <rect x="470" y="200" width="120" height="80" fill="#f3f4f6" stroke="#6b7280" stroke-width="2" rx="8"/>
  <text x="530" y="220" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold">Vercel</text>
  <text x="530" y="240" font-family="Arial" font-size="10" text-anchor="middle">CDN</text>
  <text x="530" y="258" font-family="Arial" font-size="10" text-anchor="middle">Edge Functions</text>
  
  <!-- Arrows -->
  <line x1="210" y1="100" x2="320" y2="100" stroke="#374151" stroke-width="2" marker-end="url(#arrowhead)"/>
  <line x1="480" y1="100" x2="590" y2="100" stroke="#374151" stroke-width="2" marker-end="url(#arrowhead)"/>
  <line x1="400" y1="150" x2="110" y2="200" stroke="#374151" stroke-width="1"/>
  <line x1="400" y1="150" x2="250" y2="200" stroke="#374151" stroke-width="1"/>
  <line x1="400" y1="150" x2="390" y2="200" stroke="#374151" stroke-width="1"/>
  <line x1="670" y1="150" x2="530" y2="200" stroke="#374151" stroke-width="1"/>
  
  <!-- Arrowhead marker -->
  <defs>
    <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#374151"/>
    </marker>
  </defs>
  
  <!-- Labels -->
  <text x="265" y="95" font-family="Arial" font-size="9">HTTPS</text>
  <text x="535" y="95" font-family="Arial" font-size="9">SQLAlchemy</text>
  
  <!-- User Device -->
  <circle cx="120" cy="370" r="30" fill="#e5e7eb" stroke="#6b7280" stroke-width="2"/>
  <text x="120" y="365" font-family="Arial" font-size="10" text-anchor="middle">User</text>
  <text x="120" y="380" font-family="Arial" font-size="10" text-anchor="middle">Device</text>
  
  <!-- Connection -->
  <line x1="120" y1="340" x2="130" y2="150" stroke="#374151" stroke-width="1"/>
  <text x="250" y="340" font-family="Arial" font-size="9" text-anchor="middle">Web Browser / Mobile App</text>
</svg>
```

## ✨ Key Features

- **📊 Income Report Generation**: Generate professional PDF reports with detailed income analysis
- **🔗 Multi-Platform Integration**: Connect Stripe and other income sources automatically
- **🏦 Bank-Grade Security**: JWT authentication, encrypted data, and secure API endpoints
- **📱 Responsive Design**: Works on all devices with modern, intuitive UI
- **⚡ Real-time Processing**: Generate reports in seconds, not weeks
- **🎨 Custom Styling**: Beautiful reports with professional branding

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 18+
- PostgreSQL 12+ (or PostgreSQL-compatible database)
- Stripe account for income tracking

### Backend Setup

```bash
# Clone repository
git clone https://github.com/your-username/incomeverify.git
cd incomeverify/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="postgresql://user:password@localhost:5432/incomeverify"
export STRIPE_SECRET_KEY="sk_test_your_stripe_secret"
export CLERK_SECRET_KEY="your_clerk_secret"
export PDF_API_KEY="your_pdf_api_key"

# Run database migrations
python -c "from database import create_tables; create_tables()"

# Start backend server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Set environment variables
export NEXT_PUBLIC_API_URL="http://localhost:8000"
export NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY="pk_test_your_clerk_key"

# Start development server
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to see the application.

## 🔧 API Documentation

### Authentication

All API endpoints require authentication via JWT tokens obtained from Clerk.

### Core Endpoints

#### Generate Income Report
```http
POST /api/reports/generate
{
  "date_from": "2024-01-01",
  "date_to": "2024-12-31",
  "income_sources": ["stripe"]
}
```

Response:
```json
{
  "report_id": "123e4567-e89b-12d3-a456-426614174000",
  "pdf_url": "https://storage.example.com/reports/income_report_2024.pdf",
  "generated_at": "2024-01-15T10:30:00Z"
}
```

#### Get User Reports
```http
GET /api/reports/me
```

#### Connect Stripe Account
```http
POST /api/stripe/connect
{
  "authorization_code": "ac_..."
}
```

## 📋 Data Models

### User Profile
```typescript
{
  id: string,
  email: string,
  name: string,
  planType: 'free' | 'paid' | 'premium',
  credits: number,
  stripeConnected: boolean
}
```

### Income Report
```typescript
{
  id: string,
  reportId: string,
  userId: string,
  dateFrom: Date,
  dateTo: Date,
  totalIncome: number,
  monthlyAverage: number,
  transactions: Transaction[],
  generatedAt: Date
}
```

### Transaction
```typescript
{
  id: string,
  amount: number,
  currency: string,
  date: Date,
  platform: string,
  description: string
}
```

## 🖥️ Screenshots

### Dashboard
![Dashboard](./screenshots/dashboard.png)
*Comprehensive overview of your income verification reports*

### Report Generation
![Report Generation](./screenshots/report-generation.png)
*Generate detailed income reports with custom date ranges*

### PDF Report Preview
![PDF Report](./screenshots/pdf-report.png)
*Professional PDF reports ready for banks and landlords*

### Stripe Integration
![Stripe Connect](./screenshots/stripe-connect.png)
*Secure connection to your Stripe account*

## 🛠️ Environment Variables

### Backend (.env)
```bash
DATABASE_URL=postgresql://user:pass@localhost:5432/incomeverify
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
CLERK_SECRET_KEY=your_clerk_secret_key
PDF_API_KEY=your_pdf_generation_api_key
SECRET_KEY=your_jwt_secret_key
```

### Frontend (.env.local)
```bash
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_your_clerk_publishable_key
```

## 🚢 Deployment

### Vercel (Frontend)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy to Vercel
vercel --prod
```

### Railway (Backend)
```bash
# Connect your GitHub repository to Railway
# Set environment variables in Railway dashboard
# Deploy from main branch

# Custom domain setup:
# CNAME: api.yourdomain.com -> Railway app
# CNAME: yourdomain.com -> Vercel app
```

## 📊 Monitoring & Analytics

- **Error Tracking**: Integrated Sentry for error monitoring
- **Performance**: New Relic APM for backend performance
- **Uptime**: Health check endpoints for monitoring
- **Usage**: Analytics tracking for report generation

## 🔄 Integration Notes

### Stripe Connect Setup
1. Create Stripe Connect app in Stripe Dashboard
2. Set redirect URI to `https://yoursite.com/auth/stripe/callback`
3. Configure OAuth scopes: `read_only`
4. Test with test users before production

### Clerk Configuration
1. Create Clerk application
2. Configure authentication providers (Google, GitHub)
3. Set up webhooks for user events
4. Test authentication flow

## 📝 Development

### Running Tests
```bash
# Backend tests
cd backend
python -m pytest tests/

# Frontend tests
cd frontend
npm run test
```

### Linting
```bash
# Backend
black .
flake8 .

# Frontend
npm run lint
npm run format
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

## 🆘 Support

Need help? Reach out to our support team:
- Email: support@incomeverify.app
- Discord: [Join our community](https://discord.gg/incomeverify)
- Documentation: [docs.incomeverify.app](https://docs.incomeverify.app)

## 🗓️ Roadmap

- [ ] **Q1 2024**: Multi-platform income integration (PayPal, Venmo, Square)
- [ ] **Q2 2024**: Advanced report analytics and trends
- [ ] **Q3 2024**: Direct bank integration via Plaid
- [ ] **Q4 2024**: Mobile app for iOS and Android

---

Built with ❤️ by the IncomeVerify team