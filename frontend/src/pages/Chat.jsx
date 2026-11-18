
import { useState, useRef, useEffect } from "react";
import { Send, Bot, User, FileText, LoaderCircle, MessageSquare } from "lucide-react";

const API_BASE_URL = "http://127.0.0.1:8000";

function Chat() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content:
        "Hello! I'm KnowledgeIQ. Ask me anything about your uploaded documents.",
      sources: [],
    },
  ]);

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const handleSend = async (event) => {
    event.preventDefault();

    const trimmedQuestion = question.trim();

    if (!trimmedQuestion || loading) return;

    const userMessage = {
      role: "user",
      content: trimmedQuestion,
      sources: [],
    };

    setMessages((previous) => [...previous, userMessage]);
    setQuestion("");
    setError("");
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE_URL}/api/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({
          question: trimmedQuestion,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to generate an answer");
      }

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: data.answer || "No answer was generated.",
          sources: data.sources || [],
        },
      ]);
    } catch (err) {
      setError(err.message || "Could not connect to KnowledgeIQ.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-page">
      <div className="chat-header">
        <div>
          <h1>AI Chat</h1>
          <p>Ask questions and get answers from your documents.</p>
        </div>

        <div className="chat-status">
          <span className="status-dot"></span>
          KnowledgeIQ Assistant
        </div>
      </div>

      <div className="chat-container">
        <div className="chat-messages">
          {messages.map((message, index) => (
            <div
              className={`chat-message ${message.role}`}
              key={index}
            >
              <div className="chat-avatar">
                {message.role === "assistant" ? (
                  <Bot size={20} />
                ) : (
                  <User size={20} />
                )}
              </div>

              <div className="chat-message-content">
                <div className="chat-message-label">
                  {message.role === "assistant" ? "KnowledgeIQ" : "You"}
                </div>

                <div className="chat-bubble">
                  {message.content}
                </div>

                {message.sources?.length > 0 && (
                  <div className="chat-sources">
                    <h4>
                      <FileText size={16} />
                      Sources used
                    </h4>

                    {message.sources.map((source, sourceIndex) => (
                      <div
                        className="chat-source-item"
                        key={`${source.document_name}-${source.chunk_index}-${sourceIndex}`}
                      >
                        <FileText size={16} />

                        <div>
                          <span className="source-name">
                            {source.document_name}
                          </span>

                          <span className="source-details">
                            Chunk {source.chunk_index}
                            {typeof source.score === "number" &&
                              ` · Relevance: ${(source.score * 100).toFixed(1)}%`}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="chat-message assistant">
              <div className="chat-avatar">
                <Bot size={20} />
              </div>

              <div className="chat-message-content">
                <div className="chat-message-label">KnowledgeIQ</div>
                <div className="chat-bubble typing-indicator">
                  <LoaderCircle size={17} className="loading-spinner" />
                  Searching documents and generating an answer...
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {error && (
          <div className="chat-error">
            {error}
          </div>
        )}

        <form className="chat-input-area" onSubmit={handleSend}>
          <input
            type="text"
            placeholder="Ask something about your documents..."
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            disabled={loading}
          />

          <button
            type="submit"
            disabled={loading || !question.trim()}
            title="Send message"
          >
            <Send size={19} />
            Send
          </button>
        </form>

        <p className="chat-footer-note">
          KnowledgeIQ generates answers using your uploaded documents.
        </p>
      </div>
    </div>
  );
}

export default Chat;
