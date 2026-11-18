
import {
  FileText,
  Database,
  MessageSquare,
  TrendingUp,
  Upload,
  Plus
} from "lucide-react";

function Dashboard() {
  return (
    <div className="dashboard">

      {/* Welcome Section */}
      <section className="welcome-section">
        <div>
          <h1>Welcome to KnowledgeIQ</h1>
          <p>
            Your intelligent workspace for document
            management and AI-powered knowledge retrieval.
          </p>
        </div>
      </section>

      {/* Statistics Cards */}
      <section className="stats-grid">

        <div className="stat-card">
          <div className="stat-icon blue">
            <FileText size={24} />
          </div>
          <h3>Total Documents</h3>
          <h2>0</h2>
          <p>Documents uploaded</p>
        </div>

        <div className="stat-card">
          <div className="stat-icon purple">
            <Database size={24} />
          </div>
          <h3>Knowledge Chunks</h3>
          <h2>0</h2>
          <p>Indexed text chunks</p>
        </div>

        <div className="stat-card">
          <div className="stat-icon green">
            <MessageSquare size={24} />
          </div>
          <h3>Queries</h3>
          <h2>0</h2>
          <p>Questions answered</p>
        </div>

        <div className="stat-card">
          <div className="stat-icon orange">
            <TrendingUp size={24} />
          </div>
          <h3>Retrieval Status</h3>
          <h2>Ready</h2>
          <p>Knowledge engine</p>
        </div>

      </section>

      {/* Quick Actions */}
      <section className="quick-actions">

        <h2>Quick Actions</h2>

        <div className="action-grid">

          <div className="action-card">
            <Upload size={24} />
            <h3>Upload Documents</h3>
            <p>Add new documents to your knowledge base.</p>
          </div>

          <div className="action-card">
            <MessageSquare size={24} />
            <h3>Start AI Chat</h3>
            <p>Ask questions about your documents.</p>
          </div>

          <div className="action-card">
            <Plus size={24} />
            <h3>Explore Knowledge</h3>
            <p>Explore your indexed knowledge base.</p>
          </div>

        </div>

      </section>

      {/* Recent Documents */}
      <section className="recent-documents">

        <h2>Recent Documents</h2>

        <div className="empty-state">
          <FileText size={40} />
          <h3>No documents yet</h3>
          <p>
            Upload your first document to get started
            with KnowledgeIQ.
          </p>
        </div>

      </section>

    </div>
  );
}

export default Dashboard;
