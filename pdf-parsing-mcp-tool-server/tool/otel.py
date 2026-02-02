from config import settings
from opentelemetry import trace
from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor


def setup_opentelemetry() -> None:
    """
    Cloud Run–safe OpenTelemetry setup.
    Must be called BEFORE MCP server starts.
    """

    resource = Resource.create({SERVICE_NAME: settings.TOOL_NAME})
    provider = TracerProvider(resource=resource)
    exporter = CloudTraceSpanExporter(project_id=settings.GOOGLE_CLOUD_PROJECT)
    provider.add_span_processor(BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)
    return trace.get_tracer(__name__)


tracer = setup_opentelemetry()
