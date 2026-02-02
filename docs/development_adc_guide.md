# Google Cloud Application Default Credentials (ADC) Setup Guide

This guide explains how to set up Application Default Credentials (ADC) for accessing Google Cloud services by generating the `application_default_credentials.json` file and placing it in the root directory of your project. It also covers relevant `gcloud` commands for verification and troubleshooting.

## Prerequisites

- A Google Cloud Platform (GCP) account with access to the desired project.
- A corporate GCP-linked email for authentication.

## Step 1: Install Google Cloud SDK (CLI)

1. Download and install the Google Cloud SDK from [https://cloud.google.com/sdk/docs/install](https://cloud.google.com/sdk/docs/install).
2. Initialize the SDK by running:

   ```bash
   gcloud init
   ```

   Follow the prompts to configure your project and authentication settings.

## Step 2: Authenticate and Generate ADC File

1. Authenticate with your corporate GCP-linked email:

   ```bash
   gcloud auth application-default login
   ```

   - This command opens a browser window for authentication and generates the `application_default_credentials.json` file, typically stored at `~/.config/gcloud/application_default_credentials.json`.
   - **Note**: The token in this JSON file will expire periodically. To refresh it, rerun the above command to generate a new file with an updated token.

2. Set the quota project for billing purposes:

   ```bash
   gcloud auth application-default set-quota-project arabbank-host-prj
   ```

3. Move the generated `application_default_credentials.json` file to the root directory of your project:

   ```bash
   mv ~/.config/gcloud/application_default_credentials.json .
   ```

## Step 3: Verify Configuration

Use the following commands to check your setup:

- **`gcloud config list`**:
  Displays the current `gcloud` configuration, including the active project, account, and other settings.

- **`gcloud auth list`**:
  Lists all authenticated accounts and indicates which one is currently active.

- **`gcloud auth application-default print-access-token`**:
  Prints the current access token used by ADC. Useful for debugging authentication issues.

## Step 4: Reset Authentication (Optional)

If you need to reset your credentials or troubleshoot issues, use these commands:

- **`gcloud auth application-default revoke`**:
  Revokes the ADC credentials, removing the `application_default_credentials.json` file.

- **`gcloud auth revoke --all`**:
  Revokes all user account credentials stored in the `gcloud` configuration, including ADC and other authenticated accounts.

## Important Notes

- Ensure the `application_default_credentials.json` file is not committed to version control (e.g., add it to `.gitignore`) to prevent exposing sensitive credentials.
- Regularly refresh the ADC file by running `gcloud auth application-default login` when the token expires.
- Always verify the project ID (`arabbank-host-prj`) matches your intended GCP project.
