import { useState } from "react";
import {
  BookOpen,
  GraduationCap,
  Sparkles,
  LoaderCircle,
  AlertCircle,
  FileText,
  Brain,
} from "lucide-react";

import { generateStudyMaterial } from "./services/studyService";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function MarkdownContent({ content }) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm]}
      components={{
        h1: ({ children }) => (
          <h1 className="mb-4 mt-6 text-2xl font-bold text-white">
            {children}
          </h1>
        ),
        h2: ({ children }) => (
          <h2 className="mb-3 mt-6 text-xl font-bold text-white">{children}</h2>
        ),
        h3: ({ children }) => (
          <h3 className="mb-2 mt-5 text-lg font-semibold text-violet-300">
            {children}
          </h3>
        ),
        p: ({ children }) => (
          <p className="mb-4 leading-7 text-slate-300">{children}</p>
        ),
        strong: ({ children }) => (
          <strong className="font-bold text-white">{children}</strong>
        ),
        ul: ({ children }) => (
          <ul className="mb-4 ml-6 list-disc space-y-2 text-slate-300">
            {children}
          </ul>
        ),
        ol: ({ children }) => (
          <ol className="mb-4 ml-6 list-decimal space-y-2 text-slate-300">
            {children}
          </ol>
        ),
        li: ({ children }) => <li>{children}</li>,
        blockquote: ({ children }) => (
          <blockquote className="my-4 border-l-4 border-violet-500 pl-4 italic text-slate-400">
            {children}
          </blockquote>
        ),
        hr: () => <hr className="my-6 border-slate-700" />,
        table: ({ children }) => (
          <div className="my-5 overflow-x-auto">
            <table className="w-full border-collapse text-left text-sm">
              {children}
            </table>
          </div>
        ),
        th: ({ children }) => (
          <th className="border border-slate-700 bg-slate-800 p-3 text-white">
            {children}
          </th>
        ),
        td: ({ children }) => (
          <td className="border border-slate-700 p-3 text-slate-300">
            {children}
          </td>
        ),
        code: ({ children }) => (
          <code className="rounded bg-slate-800 px-2 py-1 text-violet-300">
            {children}
          </code>
        ),
      }}
    >
      {typeof content === "string" ? content : ""}
    </ReactMarkdown>
  );
}

function App() {
  const [topic, setTopic] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  async function handleGenerate(event) {
    event.preventDefault();

    if (!topic.trim()) {
      setError("Please enter a topic first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const cleanTopic = topic.trim().replace(/[.!?]+$/, "");
const data = await generateStudyMaterial(cleanTopic);
      setResult(data);
    } catch (err) {
      setError(err.message || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      {/* Header */}
      <header className="border-b border-slate-800 bg-slate-900 px-6 py-4">
        <div className="mx-auto flex max-w-5xl items-center gap-3">
          <div className="rounded-xl bg-violet-600 p-2">
            <GraduationCap size={24} />
          </div>

          <h1 className="text-xl font-bold">LearnMate AI</h1>
        </div>
      </header>

      {/* Main */}
      <main className="mx-auto max-w-5xl px-5 py-12">
        <div className="mb-10 text-center">
          <div className="mb-4 inline-flex rounded-full bg-violet-500/10 px-4 py-2 text-sm text-violet-300">
            <Sparkles size={16} className="mr-2" />
            AI-Powered Learning
          </div>

          <h2 className="text-3xl font-bold md:text-4xl">
            Generate Study Material
          </h2>

          <p className="mx-auto mt-3 max-w-xl text-slate-400">
            Enter any topic and let AI generate an explanation, summary and quiz
            to support your learning.
          </p>
        </div>

        {/* Topic Form */}
        <form
          onSubmit={handleGenerate}
          className="rounded-2xl border border-slate-800 bg-slate-900 p-6 md:p-8"
        >
          <label htmlFor="topic" className="mb-3 block text-sm font-semibold">
            Enter your study topic
          </label>

          <input
            id="topic"
            type="text"
            value={topic}
            onChange={(event) => setTopic(event.target.value)}
            placeholder="e.g. Machine Learning, Python, Neural Networks..."
            className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-4 text-white outline-none transition placeholder:text-slate-500 focus:border-violet-500"
          />

          <button
            type="submit"
            disabled={loading}
            className="mt-5 flex w-full items-center justify-center gap-2 rounded-xl bg-violet-600 px-5 py-4 font-semibold transition hover:bg-violet-500 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? (
              <>
                <LoaderCircle size={20} className="animate-spin" />
                Generating...
              </>
            ) : (
              <>
                <Sparkles size={19} />
                Generate Study Material
              </>
            )}
          </button>
        </form>

        {/* Error */}
        {error && (
          <div className="mt-6 flex items-start gap-3 rounded-xl border border-red-500/30 bg-red-500/10 p-4 text-red-300">
            <AlertCircle size={20} className="mt-0.5 shrink-0" />
            <p>{error}</p>
          </div>
        )}

        {/* Generated Result */}
        {result && (
          <section className="mt-10 space-y-6">
            <div>
              <p className="text-sm text-violet-400">
                GENERATED STUDY MATERIAL
              </p>

              <h2 className="mt-2 text-2xl font-bold">{result.topic}</h2>
            </div>

            {/* Explanation */}
            <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex items-center gap-3">
                <div className="rounded-lg bg-violet-500/10 p-2 text-violet-400">
                  <BookOpen size={21} />
                </div>

                <h3 className="text-lg font-semibold">Explanation</h3>
              </div>

              <MarkdownContent content={result.explanation} />
            </div>

            {/* Summary */}
            <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex items-center gap-3">
                <div className="rounded-lg bg-blue-500/10 p-2 text-blue-400">
                  <FileText size={21} />
                </div>

                <h3 className="text-lg font-semibold">Summary</h3>
              </div>

              <MarkdownContent content={result.summary} />
            </div>

            {/* Quiz */}
            <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex items-center gap-3">
                <div className="rounded-lg bg-emerald-500/10 p-2 text-emerald-400">
                  <Brain size={21} />
                </div>

                <h3 className="text-lg font-semibold">Quiz</h3>
              </div>

              <MarkdownContent
                content={
                  typeof result.quiz === "string"
                    ? result.quiz
                    : JSON.stringify(result.quiz, null, 2)
                }
              />
            </div>
          </section>
        )}

        <footer className="mt-16 border-t border-slate-800 pt-6 text-center text-sm text-slate-500">
          LearnMate AI · AI-Powered Study Material Generation
        </footer>
      </main>
    </div>
  );
}

export default App;
