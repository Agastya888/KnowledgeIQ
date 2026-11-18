
import { Search, Bell, User } from "lucide-react";

function Navbar() {
  return (
    <header className="navbar">

      <div className="navbar-left">
        <h2>Dashboard</h2>
        <p>Welcome back to KnowledgeIQ</p>
      </div>

      <div className="navbar-right">

        <div className="search-box">
          <Search size={18} />
          <input
            type="text"
            placeholder="Search documents..."
          />
        </div>

        <button className="icon-button">
          <Bell size={20} />
        </button>

        <div className="user-profile">
          <div className="user-avatar">
            <User size={20} />
          </div>
          <span>Admin</span>
        </div>

      </div>

    </header>
  );
}

export default Navbar;
