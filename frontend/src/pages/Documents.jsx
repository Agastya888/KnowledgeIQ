
import { useEffect, useRef, useState } from "react";
import {
  Upload,
  FileText,
  Trash2,
  Search,
  File,
  RefreshCw,
} from "lucide-react";

const API_BASE_URL = "http://127.0.0.1:8000";

function Documents() {
  const [documents, setDocuments] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const fileInputRef = useRef(null);

  // Fetch documents from the backend.
  const fetchDocuments = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API_BASE_URL}/api/documents/`);

      if (!response.ok) {
        throw new Error("Failed to fetch documents");
      }

      const data = await response.json();
      setDocuments(data.documents || []);
    } catch (err) {
      setError(err.message || "Unable to load documents");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDocuments();
  }, []);

  // Upload a document to FastAPI.
  const handleUpload = async (event) => {
    const file = event.target.files?.[0];

    if (!file) return;

    setMessage("");
    setError("");

    const extension = file.name.split(".").pop().toLowerCase();

    if (!["pdf", "docx"].includes(extension)) {
      setError("Only PDF and DOCX files are supported.");
      event.target.value = "";
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setUploading(true);

      const response = await fetch(
        `${API_BASE_URL}/api/documents/upload`,
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Document upload failed");
      }

      if (data.status === "duplicate") {
        setMessage(`${file.name} is already uploaded.`);
      } else {
        setMessage(`${file.name} uploaded and processed successfully.`);
      }

      await fetchDocuments();
    } catch (err) {
      setError(err.message || "Something went wrong during upload");
    } finally {
      setUploading(false);
      event.target.value = "";
    }
  };

  // Delete a document from Qdrant through FastAPI.
  const handleDelete = async (filename) => {
    const confirmed = window.confirm(
      `Are you sure you want to delete "${filename}"?`
    );

    if (!confirmed) return;

    setMessage("");
    setError("");

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/documents/${encodeURIComponent(filename)}`,
        {
          method: "DELETE",
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Failed to delete document");
      }

      setMessage(`${filename} deleted successfully.`);
      await fetchDocuments();
    } catch (err) {
      setError(err.message || "Unable to delete document");
    }
  };

  const filteredDocuments = documents.filter((document) =>
    document.filename.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="documents-page">
      <div className="documents-header">
        <div>
          <h1>Documents</h1>
          <p>Upload and manage your knowledge base documents.</p>
        </div>

        <button
          className="upload-button"
          onClick={() => fileInputRef.current?.click()}
          disabled={uploading}
        >
          <Upload size={18} />
          {uploading ? "Uploading..." : "Upload Document"}
        </button>

        <input
          ref={fileInputRef}
          type="file"
          accept=".pdf,.docx"
          onChange={handleUpload}
          hidden
        />
      </div>

      {message && <div className="document-message success">{message}</div>}
      {error && <div className="document-message error">{error}</div>}

      <div className="documents-toolbar">
        <div className="document-search">
          <Search size={18} />
          <input
            type="text"
            placeholder="Search documents..."
            value={searchTerm}
            onChange={(event) => setSearchTerm(event.target.value)}
          />
        </div>

        <button
          className="refresh-button"
          onClick={fetchDocuments}
          disabled={loading}
          title="Refresh documents"
        >
          <RefreshCw size={17} />
          Refresh
        </button>
      </div>

      <div className="documents-table-container">
        <table className="documents-table">
          <thead>
            <tr>
              <th>Document Name</th>
              <th>Chunks</th>
              <th>Document Hash</th>
              <th>Actions</th>
            </tr>
          </thead>

          <tbody>
            {loading ? (
              <tr>
                <td colSpan="4" className="documents-empty">
                  Loading documents...
                </td>
              </tr>
            ) : filteredDocuments.length === 0 ? (
              <tr>
                <td colSpan="4" className="documents-empty">
                  <File size={30} />
                  <p>No documents found.</p>
                </td>
              </tr>
            ) : (
              filteredDocuments.map((document, index) => (
                <tr key={`${document.filename}-${document.document_hash}-${index}`}>
                  <td>
                    <div className="document-name">
                      <FileText size={20} />
                      <span>{document.filename}</span>
                    </div>
                  </td>

                  <td>{document.chunks}</td>

                  <td className="document-hash">
                    {document.document_hash
                      ? `${document.document_hash.slice(0, 12)}...`
                      : "Legacy record"}
                  </td>

                  <td>
                    <button
                      className="delete-button"
                      onClick={() => handleDelete(document.filename)}
                      title="Delete document"
                    >
                      <Trash2 size={17} />
                    </button>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      <p className="documents-count">
        Showing {filteredDocuments.length} of {documents.length} documents
      </p>
    </div>
  );
}

export default Documents;
