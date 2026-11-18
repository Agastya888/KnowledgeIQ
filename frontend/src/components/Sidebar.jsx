
import {
  LayoutDashboard,
  FileText,
  MessageSquare,
  Settings,
  Brain
} from "lucide-react";

import { NavLink } from "react-router-dom";

function Sidebar() {
  return (
    <aside className="sidebar">

      <div className="sidebar-logo">
        <Brain size={28} />
        <h2>KnowledgeIQ</h2>
      </div>

      <nav className="sidebar-nav">

        <p className="nav-heading">MENU</p>

        <NavLink to="/" className="nav-item">
          <LayoutDashboard size={20} />
          <span>Dashboard</span>
        </NavLink>

        <NavLink to="/documents" className="nav-item">
          <FileText size={20} />
          <span>Documents</span>
        </NavLink>

        <NavLink to="/chat" className="nav-item">
          <MessageSquare size={20} />
          <span>AI Chat</span>
        </NavLink>

        <p className="nav-heading">PREFERENCES</p>

        <NavLink to="/settings" className="nav-item">
          <Settings size={20} />
          <span>Settings</span>
        </NavLink>

      </nav>

      <div className="sidebar-footer">
        <p>KnowledgeIQ v1.0</p>
      </div>

    </aside>
  );
}

export default Sidebar;
