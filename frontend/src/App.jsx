
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Sidebar from "./components/Sidebar";
import Navbar from "./components/Navbar";
import Chat from "./pages/Chat";
import Dashboard from "./pages/Dashboard";
import Documents from "./pages/Documents";

import "./App.css";

function App() {
  return (
    <BrowserRouter>

      <div className="app-container">

        <Sidebar />

        <div className="main-container">

          <Navbar />

          <main className="main-content">

            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/documents" element={<Documents />} />

              <Route path="/chat" element={<Chat />} />

              <Route
                path="/settings"
                element={<h1>Settings — Coming Soon</h1>}
              />

            </Routes>

          </main>

        </div>

      </div>

    </BrowserRouter>
  );
}

export default App;
