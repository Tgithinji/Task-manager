# TaskFlow Frontend

A modern React-based task management interface built with TailwindCSS.

## Features

- 📋 **Task Management**: View, create, edit, and delete tasks
- 🎨 **Modern UI**: Clean, responsive design with TailwindCSS
- 📱 **Mobile Friendly**: Responsive layout that works on all devices
- 🔄 **Real-time Updates**: Automatic refresh when tasks are modified
- 👥 **User Assignment**: Assign tasks to different users
- 📊 **Status Tracking**: Track task progress with status indicators

## Quick Start

### Option 1: Use the startup script (recommended)

```bash
./start.sh
```

### Option 2: Manual setup

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

## Project Structure

```
src/
├── components/
│   ├── Dashboard.jsx      # Main dashboard layout
│   ├── TaskList.jsx       # Task list with CRUD operations
│   └── TaskForm.jsx       # Task creation form
├── services/
│   └── api.js            # API service for backend communication
├── App.jsx               # Main app component
├── main.jsx             # React entry point
└── index.css            # TailwindCSS imports
```

## Components

### Dashboard

- Main layout component with responsive design
- Tab-based navigation for mobile devices
- Quick stats overview
- Integrates TaskList and TaskForm components

### TaskList

- Displays all tasks from the backend
- In-line status updates
- Task deletion with confirmation
- Loading and error states
- Empty state with helpful messaging

### TaskForm

- Create new tasks with validation
- User assignment dropdown
- Date picker for due dates
- Status selection
- Form reset and success feedback

## API Integration

The frontend communicates with the FastAPI backend at `http://localhost:8000`:

- `GET /tasks` - Fetch all tasks
- `POST /tasks` - Create new task
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task
- `GET /users` - Fetch all users

## Styling

- **TailwindCSS**: Utility-first CSS framework
- **Responsive Design**: Mobile-first approach
- **Color Scheme**: Professional blue and gray palette
- **Components**: Consistent spacing and shadows
- **Accessibility**: Focus states and proper contrast

## Development

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint
```

## Backend Integration

Ensure your FastAPI backend is running at `http://localhost:8000` before starting the frontend. The backend should have CORS enabled to allow requests from `http://localhost:5173`.

## Browser Support

- Modern browsers (Chrome, Firefox, Safari, Edge)
- Mobile browsers (iOS Safari, Chrome Mobile)
- ES6+ features required+ Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.
